from datetime import datetime
from pathlib import Path
import re
from urllib.parse import urljoin, urlparse

import streamlit as st
import requests
from docx import Document as DocxDocument

from config import BASE_DIR, RAW_DATA_DIR, REPORTS_DIR, SUPPORTED_EXTENSIONS, ensure_project_dirs
from ingest import build_vectorstore, list_source_files
from rag_chain import ask_question_optimized


st.set_page_config(page_title="本地 RAG 文档问答系统", layout="wide")
ensure_project_dirs()


def save_uploaded_files(uploaded_files) -> list[Path]:
    saved_paths = []
    for uploaded_file in uploaded_files:
        suffix = Path(uploaded_file.name).suffix.lower()
        if suffix not in SUPPORTED_EXTENSIONS:
            st.warning(f"已跳过不支持的文件：{uploaded_file.name}")
            continue
        save_path = RAW_DATA_DIR / uploaded_file.name
        save_path.write_bytes(uploaded_file.getbuffer())
        saved_paths.append(save_path)
    return saved_paths


def normalize_docsify_base_url(url: str) -> str:
    parsed = urlparse(url.strip())
    if not parsed.scheme or not parsed.netloc:
        raise ValueError("请输入完整的在线文档地址，例如 https://datawhalechina.github.io/handy-ollama/#/")
    path = parsed.path
    if not path.endswith("/"):
        path = path.rsplit("/", 1)[0] + "/"
    return f"{parsed.scheme}://{parsed.netloc}{path}"


def fetch_text(url: str) -> str:
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    response.encoding = response.encoding or "utf-8"
    return response.text


def sidebar_links_to_markdown_urls(base_url: str, sidebar_text: str) -> list[str]:
    links = re.findall(r"\[[^\]]+\]\(([^)]+)\)", sidebar_text)
    markdown_urls = []
    for link in links:
        link = link.strip()
        if not link or link.startswith(("http://", "https://", "#", "mailto:")):
            continue
        clean_link = link.split("#", 1)[0].split("?", 1)[0].lstrip("/")
        if not clean_link:
            clean_link = "README.md"
        elif clean_link.endswith("/"):
            clean_link = f"{clean_link}README.md"
        elif not clean_link.endswith(".md"):
            clean_link = f"{clean_link}.md"
        markdown_urls.append(urljoin(base_url, clean_link))
    return markdown_urls


def safe_markdown_filename(url: str, index: int) -> str:
    parsed = urlparse(url)
    stem = parsed.path.strip("/").replace("/", "_") or "README"
    stem = re.sub(r"[^0-9A-Za-z._-]+", "_", stem)
    if stem.lower().endswith(".md"):
        stem = stem[:-3]
    return f"{index:02d}_{stem}.md"


def import_docsify_markdown(url: str) -> dict[str, int]:
    base_url = normalize_docsify_base_url(url)
    output_dir = RAW_DATA_DIR / "handy_ollama"
    output_dir.mkdir(parents=True, exist_ok=True)

    candidate_urls = [urljoin(base_url, "README.md")]
    try:
        sidebar_text = fetch_text(urljoin(base_url, "_sidebar.md"))
        candidate_urls.extend(sidebar_links_to_markdown_urls(base_url, sidebar_text))
    except requests.RequestException:
        sidebar_text = ""

    seen = set()
    saved_count = 0
    failed_count = 0
    for markdown_url in candidate_urls:
        if markdown_url in seen:
            continue
        seen.add(markdown_url)
        try:
            content = fetch_text(markdown_url).strip()
        except requests.RequestException:
            failed_count += 1
            continue
        if not content:
            failed_count += 1
            continue
        file_path = output_dir / safe_markdown_filename(markdown_url, saved_count + 1)
        header = (
            f"<!-- 来源：{markdown_url} -->\n"
            f"<!-- 导入时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} -->\n\n"
        )
        file_path.write_text(header + content + "\n", encoding="utf-8")
        saved_count += 1

    return {"saved": saved_count, "failed": failed_count}


def init_history_state() -> None:
    if "qa_history" not in st.session_state:
        st.session_state.qa_history = []
    if "save_dir" not in st.session_state:
        st.session_state.save_dir = str(REPORTS_DIR)
    if "docsify_url" not in st.session_state:
        st.session_state.docsify_url = ""


def resolve_save_dir(raw_path: str) -> Path:
    path_text = raw_path.strip() or str(REPORTS_DIR)
    path = Path(path_text).expanduser()
    if not path.is_absolute():
        path = BASE_DIR / path
    path.mkdir(parents=True, exist_ok=True)
    return path


def source_to_dict(doc, index: int) -> dict:
    return {
        "index": index,
        "source": doc.metadata.get("source", "未知来源"),
        "chunk_id": doc.metadata.get("chunk_id", index),
        "content": doc.page_content,
    }


def format_record_markdown(record: dict) -> str:
    lines = [
        f"## 问题 {record['index']}: {record['question']}",
        "",
        f"- 时间：{record['created_at']}",
        "",
    ]
    if record.get("warnings"):
        lines.extend(["### 运行提示", ""])
        lines.extend(f"- {warning}" for warning in record["warnings"])
        lines.append("")
    lines.extend([
        "### 回答",
        "",
        record["answer"],
        "",
        "### 引用片段",
        "",
    ])
    for source in record["sources"]:
        lines.extend(
            [
                f"#### 片段 {source['index']} | 来源：{source['source']} | chunk_id：{source['chunk_id']}",
                "",
                source["content"],
                "",
            ]
        )
    return "\n".join(lines).strip() + "\n"


def format_record_text(record: dict) -> str:
    lines = [
        f"问题 {record['index']}：{record['question']}",
        f"时间：{record['created_at']}",
        "",
    ]
    if record.get("warnings"):
        lines.append("运行提示：")
        lines.extend(f"- {warning}" for warning in record["warnings"])
        lines.append("")
    lines.extend([
        "回答：",
        record["answer"],
        "",
        "引用片段：",
    ])
    for source in record["sources"]:
        lines.extend(
            [
                f"片段 {source['index']} | 来源：{source['source']} | chunk_id：{source['chunk_id']}",
                source["content"],
                "",
            ]
        )
    return "\n".join(lines).strip() + "\n"


def export_answers(records: list[dict], file_format: str, save_dir: Path) -> Path:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    suffix = {"txt": ".txt", "Markdown": ".md", "Word": ".docx"}[file_format]
    if len(records) == 1:
        file_name = f"rag_answer_{records[0]['index']}_{timestamp}{suffix}"
    else:
        file_name = f"rag_answers_all_{timestamp}{suffix}"
    path = save_dir / file_name

    if file_format == "txt":
        content = "\n\n".join(format_record_text(record) for record in records)
        path.write_text(content, encoding="utf-8")
        return path

    if file_format == "Markdown":
        content = "# RAG 问答记录\n\n" + "\n\n".join(
            format_record_markdown(record) for record in records
        )
        path.write_text(content, encoding="utf-8")
        return path

    doc = DocxDocument()
    doc.add_heading("RAG 问答记录", level=1)
    for record in records:
        doc.add_heading(f"问题 {record['index']}: {record['question']}", level=2)
        doc.add_paragraph(f"时间：{record['created_at']}")
        if record.get("warnings"):
            doc.add_heading("运行提示", level=3)
            for warning in record["warnings"]:
                doc.add_paragraph(warning, style="List Bullet")
        doc.add_heading("回答", level=3)
        doc.add_paragraph(record["answer"])
        doc.add_heading("引用片段", level=3)
        for source in record["sources"]:
            doc.add_paragraph(
                f"片段 {source['index']} | 来源：{source['source']} | chunk_id：{source['chunk_id']}"
            )
            doc.add_paragraph(source["content"])
    doc.save(path)
    return path


def render_sources(sources: list[dict], use_expanders: bool = True) -> None:
    for source in sources:
        title = f"片段 {source['index']} | 来源：{source['source']} | chunk_id：{source['chunk_id']}"
        if use_expanders:
            with st.expander(title):
                st.write(source["content"])
        else:
            st.markdown(f"**{title}**")
            st.write(source["content"])


def save_records(records: list[dict], file_format: str, raw_save_dir: str) -> None:
    if not records:
        st.warning("当前没有可保存的回答。")
        return
    try:
        save_dir = resolve_save_dir(raw_save_dir)
        saved_path = export_answers(records, file_format, save_dir)
        st.success(f"已保存：{saved_path}")
    except Exception as exc:
        st.error(f"保存失败：{exc}")


def read_file_preview(path: Path, max_chars: int = 2000) -> str:
    for encoding in ("utf-8", "utf-8-sig", "gbk"):
        try:
            return path.read_text(encoding=encoding)[:max_chars]
        except UnicodeDecodeError:
            continue
    return path.read_text(encoding="utf-8", errors="ignore")[:max_chars]


def infer_knowledge_keyword(path: Path) -> str:
    name = path.name.lower()
    filename_rules = [
        ("Ollama", ["ollama"]),
        ("LangChain", ["langchain"]),
        ("ChromaDB", ["chroma"]),
        ("Streamlit", ["streamlit", "file_uploader"]),
        ("RAG论文", ["paper", "papers", "论文"]),
        ("RAG", ["rag"]),
    ]
    for keyword, patterns in filename_rules:
        if any(pattern in name for pattern in patterns):
            return keyword

    text = read_file_preview(path).lower()
    content_rules = [
        ("LangChain", ["langchain"]),
        ("ChromaDB", ["chromadb", "向量数据库", "vector database"]),
        ("Streamlit", ["streamlit", "file_uploader", "上传组件"]),
        ("RAG论文", ["flashrag", "arxiv", "survey", "论文"]),
        ("RAG", ["rag", "检索增强生成", "embedding", "prompt", "文本切分"]),
        ("Ollama", ["ollama", "qwen", "deepseek", "本地模型", "大模型部署"]),
    ]
    for keyword, patterns in content_rules:
        if any(pattern in text for pattern in patterns):
            return keyword
    return "文档资料"


def summarize_knowledge(source_files: list[Path]) -> tuple[list[str], list[tuple[str, str]]]:
    file_keywords = [(path.name, infer_knowledge_keyword(path)) for path in source_files]
    seen_keywords = []
    for _, keyword in file_keywords:
        if keyword not in seen_keywords:
            seen_keywords.append(keyword)

    preferred_order = ["RAG", "Ollama", "LangChain", "ChromaDB", "Streamlit", "RAG论文", "文档资料"]
    ordered_keywords = [
        keyword for keyword in preferred_order
        if keyword in seen_keywords
    ]
    ordered_keywords.extend(
        keyword for keyword in seen_keywords
        if keyword not in ordered_keywords
    )
    return ordered_keywords, file_keywords


init_history_state()

st.markdown(
    """
    <style>
    [data-testid="collapsedControl"]::after,
    [data-testid="stSidebarCollapsedControl"]::after {
        content: "知识库管理";
        margin-left: 4px;
        padding: 2px 4px;
        border: 0;
        background: transparent;
        color: #111827;
        font-size: 13px;
        font-weight: 600;
        white-space: nowrap;
        line-height: 1.2;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("RAG专业文档问答")
st.caption("基于 Conda + Python + LangChain + ChromaDB + Streamlit + Ollama")
st.info("当前问答模式：Prompt Engineering 优化 RAG。基础 RAG 与非 RAG 方案保留在评测模块中作为对照组。")

with st.sidebar:
    st.header("知识库管理")
    st.write("支持上传：MD、TXT、PDF、DOCX")
    uploaded_files = st.file_uploader(
        "上传文档",
        type=[extension.lstrip(".") for extension in sorted(SUPPORTED_EXTENSIONS)],
        accept_multiple_files=True,
    )

    if st.button("保存上传文档", use_container_width=True):
        if not uploaded_files:
            st.warning("请先选择要上传的文档。")
        else:
            saved = save_uploaded_files(uploaded_files)
            st.success(f"已保存 {len(saved)} 个文档到 data/raw/。")

    st.divider()
    st.subheader("在线文档导入")
    docs_url = st.text_input(
        "Docsify 文档地址",
        key="docsify_url",
        placeholder="例如：https://datawhalechina.github.io/handy-ollama/#/",
    )
    if st.button("导入在线技术文档", use_container_width=True):
        try:
            with st.spinner("正在下载在线 Markdown 文档..."):
                result = import_docsify_markdown(docs_url)
            if result["saved"] == 0:
                st.warning("未成功导入文档，请检查该站点是否暴露 README.md 或 _sidebar.md。")
            else:
                st.success(
                    f"已导入 {result['saved']} 个 Markdown 文档到 data/raw/handy_ollama/。"
                )
                st.info("向量库尚未刷新，请手动点击“重新构建知识库”。")
        except Exception as exc:
            st.error(f"在线文档导入失败：{exc}")

    if st.button("重新构建知识库", type="primary", use_container_width=True):
        try:
            with st.spinner("正在解析文档、生成向量并写入 ChromaDB..."):
                result = build_vectorstore(reset=True)
            st.success(f"构建完成：{result['documents']} 个文档，{result['chunks']} 个文本片段。")
        except Exception as exc:
            st.error(f"知识库构建失败：{exc}")
            st.info("请确认 Ollama 已启动，并已下载 qwen3:0.6b 与 nomic-embed-text。")

    source_files = list_source_files()

    st.divider()
    st.subheader("已有知识")
    if source_files:
        knowledge_keywords, file_keywords = summarize_knowledge(source_files)
        st.write("、".join(knowledge_keywords))
        with st.expander("文档关键词"):
            for file_name, keyword in file_keywords:
                st.write(f"- {file_name}：{keyword}")
    else:
        st.info("当前还没有可展示的知识主题。")

    st.divider()
    st.metric("当前文档数", len(source_files))
    if source_files:
        st.write("已收录文档：")
        for path in source_files:
            st.write(f"- {path.name}")

    st.divider()
    st.header("本次历史")
    st.metric("历史问题数", len(st.session_state.qa_history))
    if st.button("清空本次历史", use_container_width=True):
        st.session_state.qa_history = []
        st.success("本次历史已清空。")


question = st.text_input("请输入你的问题", placeholder="例如：RAG 系统为什么需要文本切分？")

if st.button("开始问答", type="primary"):
    if not question.strip():
        st.warning("请输入问题。")
    else:
        try:
            with st.spinner("正在检索知识库并调用本地大模型生成答案..."):
                result = ask_question_optimized(question.strip())
            record = {
                "index": len(st.session_state.qa_history) + 1,
                "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "question": question.strip(),
                "answer": result["answer"],
                "warnings": result.get("warnings", []),
                "sources": [
                    source_to_dict(doc, index)
                    for index, doc in enumerate(result["sources"], start=1)
                ],
            }
            st.session_state.qa_history.append(record)
        except Exception as exc:
            st.error(f"问答失败：{exc}")
            st.info("请先构建知识库，并确认 Ollama 服务正在运行。")


if st.session_state.qa_history:
    latest_record = st.session_state.qa_history[-1]
    for warning in latest_record.get("warnings", []):
        st.warning(warning)

    st.subheader("回答")
    st.write(latest_record["answer"])

    st.subheader("引用片段")
    render_sources(latest_record["sources"])

    st.divider()
    save_col1, save_col2, save_col3 = st.columns([2.8, 1.1, 1.1])
    with save_col1:
        save_dir_input = st.text_input(
            "保存路径",
            value=st.session_state.save_dir,
            help="可填写绝对路径；填写相对路径时，会相对项目目录保存。默认路径为 reports 目录。",
        )
        st.session_state.save_dir = save_dir_input
    with save_col2:
        all_save_format = st.selectbox("全部保存格式", ["txt", "Markdown", "Word"])
    with save_col3:
        st.write("")
        st.write("")
        if st.button("保存本次全部回答", type="primary", use_container_width=True):
            save_records(st.session_state.qa_history, all_save_format, save_dir_input)

    st.subheader("历史问题")
    for record in reversed(st.session_state.qa_history):
        with st.container(border=True):
            history_col, action_col = st.columns([3.2, 1])
            with history_col:
                with st.expander(
                    f"问题 {record['index']} | {record['created_at']} | {record['question']}"
                ):
                    for warning in record.get("warnings", []):
                        st.warning(warning)
                    st.write(record["answer"])
                    render_sources(record["sources"], use_expanders=False)
            with action_col:
                per_record_format = st.selectbox(
                    "保存格式",
                    ["txt", "Markdown", "Word"],
                    key=f"format_{record['index']}",
                )
                if st.button(
                    "保存这一条",
                    key=f"save_{record['index']}",
                    use_container_width=True,
                ):
                    save_records([record], per_record_format, save_dir_input)
else:
    st.info("本次还没有历史问题。完成一次问答后，这里会显示历史记录和保存选项。")
