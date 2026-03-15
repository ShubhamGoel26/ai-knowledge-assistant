import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings

import pprint

# Store the contents of files in a list
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

file_path = os.path.join(BASE_DIR, "data")
# file_path = "../data/"
documents = []
for file in os.listdir(file_path):
    if file.endswith(".pdf"):
        print(file)
        loader = PyPDFLoader(os.path.join(file_path, file))
        docs = loader.load()
        documents.extend(docs)

print(f"number of documents: {len(documents)}")

splitter = RecursiveCharacterTextSplitter(chunk_size=400, chunk_overlap=50)
chunks = splitter.split_documents(documents)
print(f"number of chunks: {len(chunks)}")
emb = HuggingFaceEmbeddings(model_name= "sentence-transformers/all-MiniLM-L6-v2")

for doc in documents:
    print("Length:", len(doc.page_content))
