from .retrieval import Retriever
import google.genai as genai
import logging
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

class RagPipeline:
    def __init__(self, user_query):
        self.query = user_query
        self.llm_response()


    def create_prompt(self):
        retriever = Retriever()
        top_docs = retriever.search(self.query)
        context = "\n".join([doc.page_content for doc in top_docs])

        prompt = f"""
                Context:
                {context}

                Question:
                {self.query}

                You are an expert documents analyst. Answer using only the context above.
                """
        return prompt

    def llm_response(self):
        # Sending Prompt to LLM
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents= self.create_prompt()
        )

        # logging
        logger = logging.getLogger(__name__)
        logging.basicConfig(filename='RAG.log', level=logging.INFO)
        logger.info(f" Query: {self.query} | Answer: {response.text}")
        return {"answer": response.text}

