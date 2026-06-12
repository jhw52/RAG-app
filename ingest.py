import shutil
import time
from pathlib import Path
from typing import Iterable

from docx import Document as DocxDocument
from langchain_core.documents import Document
from langchain_chroma import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader

from config import (
    CHROMA_ADD_BATCH_SIZE,
    CHUNK_OVERLAP,
    CHUNK_SIZE,
    EMBEDDING_MODEL,
    OLLAMA_BASE_URL,
    RAW_DATA_DIR,
    SUPPORTED_EXTENSIONS,
    VECTORSTORE_DIR,
    VECTORSTORE_POINTER_FILE,
    ensure_project_dirs,
)
from rag_chain import OllamaHttpEmbeddings


def read_text_file(path: Path) -> str:
    for encoding in ("utf-8", "utf-8-sig", "gbk"):
        try:
            return path.read_text(encoding=encoding)
        except UnicodeDecodeError:
            continue
    return path.read_text(encoding="utf-8", errors="ignore")


def read_pdf(path: Path) -> str:
    reader = PdfReader(str(path))
    pages = []
    for index, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        if text.strip():
            pages.append(f"[第 {index} 页]\n{text}")
    return "\n\n".join(pages)


def read_docx(path: Path) -> str:
    doc = DocxDocument(str(path))
    paragraphs = [paragraph.text.strip() for paragraph in doc.paragraphs if paragraph.text.strip()]
    table_text = []
    for table in doc.tables:
        for row in table.rows:
            cells = [cell.text.strip() for cell in row.cells if cell.text.strip()]
            if cells:
                table_text.append(" | ".join(cells))
    return "\n".join(paragraphs + table_text)


def load_document(path: Path) -> Document:
    suffix = path.suffix.lower()
    if suffix in {".md", ".txt"}:
        text = read_text_file(path)
    elif suffix == ".pdf":
        text = read_pdf(path)
    elif suffix == ".docx":
        text = read_docx(path)
    else:
        raise ValueError(f"不支持的文件类型：{path.name}")

    if not text.strip():
        raise ValueError(f"文档没有解析出有效文本：{path.name}")

    try:
        source = str(path.relative_to(RAW_DATA_DIR)).replace("\\", "/")
    except ValueError:
        source = path.name

    return Document(
        page_content=text,
        metadata={
            "source": source,
            "path": str(path.relative_to(Path.cwd())) if path.is_relative_to(Path.cwd()) else str(path),
        },
    )


def list_source_files(source_dir: Path = RAW_DATA_DIR) -> list[Path]:
    if not source_dir.exists():
        return []
    return sorted(
        path for path in source_dir.rglob("*")
        if path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS
    )


def split_documents(documents: Iterable[Document]) -> list[Document]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", "。", "；", ";", "，", ",", " ", ""],
    )
    chunks = splitter.split_documents(list(documents))
    for index, chunk in enumerate(chunks, start=1):
        chunk.metadata["chunk_id"] = index
    return chunks


def reset_vectorstore() -> None:
    if VECTORSTORE_DIR.exists():
        shutil.rmtree(VECTORSTORE_DIR)
    VECTORSTORE_DIR.mkdir(parents=True, exist_ok=True)


def prepare_vectorstore_dir(reset: bool) -> Path:
    if not reset:
        VECTORSTORE_DIR.mkdir(parents=True, exist_ok=True)
        return VECTORSTORE_DIR

    timestamp = time.strftime("%Y%m%d_%H%M%S")
    build_dir = VECTORSTORE_DIR.with_name(f"{VECTORSTORE_DIR.name}_{timestamp}")
    if build_dir.exists():
        shutil.rmtree(build_dir)
    build_dir.mkdir(parents=True, exist_ok=True)
    return build_dir


def activate_vectorstore(build_dir: Path, reset: bool) -> None:
    if not reset or build_dir == VECTORSTORE_DIR:
        return

    relative_path = build_dir.relative_to(VECTORSTORE_POINTER_FILE.parent)
    VECTORSTORE_POINTER_FILE.write_text(str(relative_path).replace("\\", "/"), encoding="utf-8")


def build_vectorstore(source_dir: Path = RAW_DATA_DIR, reset: bool = True) -> dict[str, int]:
    ensure_project_dirs()
    files = list_source_files(source_dir)
    if not files:
        raise FileNotFoundError(f"没有找到可入库文档，请把文档放入 {source_dir}")

    documents = [load_document(path) for path in files]
    chunks = split_documents(documents)
    if not chunks:
        raise ValueError("文档切分后没有生成有效片段")

    persist_dir = prepare_vectorstore_dir(reset)

    embeddings = OllamaHttpEmbeddings(model=EMBEDDING_MODEL, base_url=OLLAMA_BASE_URL)
    vectorstore = Chroma(
        persist_directory=str(persist_dir),
        embedding_function=embeddings,
    )
    for start in range(0, len(chunks), CHROMA_ADD_BATCH_SIZE):
        vectorstore.add_documents(chunks[start:start + CHROMA_ADD_BATCH_SIZE])

    # Force initialization before returning so connection errors surface early.
    vectorstore.similarity_search("RAG", k=1)
    activate_vectorstore(persist_dir, reset)
    return {"documents": len(documents), "chunks": len(chunks)}


if __name__ == "__main__":
    result = build_vectorstore()
    print(f"知识库构建完成：{result['documents']} 个文档，{result['chunks']} 个文本片段。")
