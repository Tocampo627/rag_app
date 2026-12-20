from configs.config import DOCUMENT_FILENAME, DATABASE_PATH, COLLECTION_NAME
from repositories.vector_repo import connect_db, VectorRepository


def load_chunks(file_name:str) -> list[str]:

    with open(file_name,"r") as f:
        text:str = f.read()

    chunks:list[str] = []

    sections:list[str] = text.split("\n\n")

    for chunk in sections:
        clean_chunk =chunk.strip()

        if clean_chunk != "":
            chunks.append(clean_chunk)


    #List comprehension
    #chunks:list[str] = [chunk.strip() for chunk in text.split("\n\n") if chunk.strip()]

    print(f"Loaded {len(chunks)} chunks/paragraphs form {file_name}")
    print(chunks)
    return chunks


if __name__ == "__main__":
    chunks = load_chunks(DOCUMENT_FILENAME)

    if not chunks:
        raise ValueError("No chunks found")

    client = connect_db(DATABASE_PATH)
    repository = VectorRepository(client)

    repository.delete_collection(COLLECTION_NAME)

    collection = repository.get_collection() # get the existing table

    repository.add_to_collection(collection, chunks) ## add the chunks to the table

    print(f"Stored documents: {collection.count()}")