from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
VECTORSTORE_DIR = BASE_DIR / "vectorstore"
VECTORSTORE_POINTER_FILE = BASE_DIR / "vectorstore_current.txt"
REPORTS_DIR = BASE_DIR / "reports"
EVAL_FILE = DATA_DIR / "eval_questions.csv"
EVAL_ANSWERS_FILE = REPORTS_DIR / "eval_answers.xlsx"
EVAL_SCORES_FILE = REPORTS_DIR / "eval_scores.xlsx"

GENERATION_MODEL = "qwen3:0.6b"
EMBEDDING_MODEL = "nomic-embed-text"
OLLAMA_BASE_URL = "http://127.0.0.1:11434"

CHUNK_SIZE = 500
CHUNK_OVERLAP = 80
RETRIEVER_TOP_K = 8
CHROMA_ADD_BATCH_SIZE = 4

SUPPORTED_EXTENSIONS = {".md", ".txt", ".pdf", ".docx"}


def ensure_project_dirs() -> None:
    """Create runtime directories required by the app."""
    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    VECTORSTORE_DIR.mkdir(parents=True, exist_ok=True)
