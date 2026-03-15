from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from .rag_pipeline import RagPipeline
app = FastAPI()


@app.get("/")
def home():
    return {"message": "ML Service Running"}


class TextInput(BaseModel):
    text: str

@app.post("/ask")
def ask(input: TextInput):
    try:
        if not input.text or not input.text.strip():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Input text cannot be empty or whitespace."
            )

        query = input.text
        answer = RagPipeline(query)
        return {"answer": answer}

    except HTTPException as http_err:
        raise http_err

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )




