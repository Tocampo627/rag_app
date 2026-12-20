from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DOCUMENT_FILENAME = str(BASE_DIR / "data" / "profile.txt")
DATABASE_PATH = str(BASE_DIR / "chroma_db")
COLLECTION_NAME = "personal_profile"

OLLAMA_URL = "http://localhost:11434"
EMBEDDING_MODEL = "nomic-embed-text"
CHAT_MODEL = "qwen2.5:0.5b"

TOP_K = 2
