from chromadb import ClientAPI
from chromadb import Collection
from chromadb.errors import NotFoundError

from configs.config import EMBEDDING_MODEL, OLLAMA_URL, COLLECTION_NAME
import chromadb
from chromadb.utils.embedding_functions.ollama_embedding_function import (OllamaEmbeddingFunction)


def connect_db(database_path:str) -> ClientAPI:
    return chromadb.PersistentClient(path=database_path)

def connect_ollama_embedding_model(given_model_name:str, given_url:str) -> OllamaEmbeddingFunction:
    return OllamaEmbeddingFunction(
        model_name=given_model_name,
        url=given_url,
    )


class VectorRepository:
    def __init__(self, client:ClientAPI):
        self.client = client
        self.ef = connect_ollama_embedding_model(EMBEDDING_MODEL, OLLAMA_URL)


    def get_collection(self) -> Collection:
        return self.client.get_or_create_collection(
            name=COLLECTION_NAME,
            embedding_function=self.ef
        )


    def add_to_collection(self, collection:Collection, chunks:list[str]) -> None:

        collection.add(
            ids=[f"chunk{i}" for i in range(len(chunks))],
            documents=chunks,  # the actual text content
            metadatas=
            [
                {
                    "source": "profile",
                    "chunk_index": i}
                for i in range(len(chunks))
            ],

        )

        print(f"Added {len(chunks)} successfully to the personal profile collection")
        print("Knowledge base built successfully")

    def delete_collection(self, collection_name:str):
        try:
            self.client.delete_collection(name=collection_name)
            print("Knowledge base DELETED successfully")
        except NotFoundError:
            print("Collection does not exist")

    def retrieve_chunks(self, collection:Collection, question:str, top_k) -> list[str]:
        results =  collection.query(
            query_texts = [question],
            n_results=top_k
        )
        documents = results["documents"]

        return documents[0] if documents else []
