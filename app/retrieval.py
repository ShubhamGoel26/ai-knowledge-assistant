from langchain_community.vectorstores import FAISS
from .embeddings import chunks, emb

# Create a retriever CLass to retrieve top 3 closest chunks based on user's query.
class Retriever:
    def __init__(self):
        self.query =None
        self.chunks = chunks
        self.emb = emb
        # Create vector database
        self.db = FAISS.from_documents(self.chunks, self.emb)
        self.db.save_local("../vectorstore/faiss_index")

    def search(self, query, k = 3):
        results = self.db.similarity_search(query, k=k)
        return results




