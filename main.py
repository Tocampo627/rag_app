from fastapi import FastAPI

from configs.config import DATABASE_PATH, DOCUMENT_FILENAME, COLLECTION_NAME
from repositories.vector_repo import connect_db, VectorRepository
from scripts.build_knowledge_base import load_chunks
from service.rag_service import RagService

app = FastAPI()

client = connect_db(DATABASE_PATH)
repository = VectorRepository(client)
collection = repository.get_collection()

rag_service = RagService(collection, repository)

@app.get("/ask")
def ask(question:str):

    return rag_service.ask(question)


#if __name__ == '__main__':
    # chunks = load_chunks(DOCUMENT_FILENAME)
    # client = connect_db(DATABASE_PATH)
    # repository = VectorRepository(client)
    # collection = repository.get_collection()
    # rag_service = RagService(collection, repository)
    # #repository.delete_collection(COLLECTION_NAME)