# 本地 RAG 专业文档问答系统

本项目是《Ollama 大模型部署与 NLP 应用》课程设计的程序部分，采用 Conda、Python、LangChain、ChromaDB、Streamlit 和 Ollama 实现本地专业文档问答。

## 1. 环境准备

创建 Conda 环境：

```powershell
conda env create -f environment.yml
conda activate rag-course
```

如果环境已存在，也可以使用：

```powershell
conda activate rag-course
pip install -r requirements.txt
```

安装并启动 Ollama 后，下载模型：

```powershell
ollama pull qwen3:0.6b
ollama pull nomic-embed-text
```

## 2. 构建知识库

项目已经准备了一份初始 RAG 技术文档：

```text
data/raw/rag_technical_guide.md
```

构建向量知识库：

```powershell
python ingest.py
```

## 3. 启动 Web 系统

```powershell
streamlit run app.py
```

打开页面后可以：

- 上传 MD、TXT、PDF、DOCX 文档
- 点击“重新构建知识库”
- 输入问题进行文档问答
- 查看回答引用的文档片段和来源

## 4. 运行评测

先构建知识库，再运行：

```powershell
python evaluate.py
```

评测结果会保存为便于阅读的 Excel 表格：

```text
reports/eval_answers.xlsx
reports/eval_scores.xlsx
```

其中 `eval_answers.xlsx` 保存问题编号、问题、示例回答、非 RAG 回答和 RAG 回答；`eval_scores.xlsx` 保存耗时、文本重合度、自动评分和对比结论。Excel 表格会自动换行，并根据内容估算列宽和行高，方便人工阅读。

## 5. 迁移到其他电脑

复制整个项目目录后，在新电脑上执行：

```powershell
conda env create -f environment.yml
conda activate rag-course
ollama pull qwen3:0.6b
ollama pull nomic-embed-text
python ingest.py
streamlit run app.py
```

注意：`vectorstore/` 可以重新生成，不需要作为核心交付文件。
