from fastapi import FastAPI
from backend.rag import rag_agent
from backend.data_models import Prompt, RagResponse

app = FastAPI()


@app.post("/ask", response_model=RagResponse)
async def ask_question(prompt: Prompt):
    response = await rag_agent.run(prompt.prompt)
    return response.output
