import ollama
from chromadb.api.models.Collection import Collection

from configs.config import TOP_K, CHAT_MODEL
from repositories.vector_repo import VectorRepository


class RagService:

    def __init__(self, collection:Collection, repository:VectorRepository):
        self.collection = collection
        self.repository = repository


    def ask(self, question:str):
        ## Retrieve
        chunks = self.repository.retrieve_chunks(self.collection,question,TOP_K)
        print(f" here are the chunks ===> {chunks}")
        context = "\n\n".join(chunks)

        # step 2 augmentation
        augmented_prompt= f'''
            Use the following context to answer the question.
            if the context does not contain relevant information, say so.
            context:
            {context}
            
            question
            {question}
    
        '''
        print(augmented_prompt)
        # step 3 generate

        response = ollama.chat(
            model = CHAT_MODEL,
            messages = [{"role":"user", "content": augmented_prompt}]
        )

        return {
            "question":question,
            "answer": response["message"]["content"],
            "context_used": chunks
        }
