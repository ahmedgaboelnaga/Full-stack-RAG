from pydantic_ai import Agent
from backend.data_models import Prompt, RagResponse
from pydantic_ai.models.google import GoogleModel
from pydantic_ai.providers.google import GoogleProvider
from backend.constants import VECTOR_DATABASE_PATH
import lancedb
from dotenv import load_dotenv
import os

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")


vector_db = lancedb.connect(VECTOR_DATABASE_PATH)

provider = GoogleProvider(api_key=GOOGLE_API_KEY)
model = GoogleModel(provider=provider, model_name="gemini-2.5-flash-lite")

rag_agent = Agent(
    model=model,
    retries=2,
    system_prompt=(
        "You are an expert in rabbit races and knows how to distinguish between different rabbit breeds. You have access to a knowledge base of rabbit information, and you can use this information to answer questions about rabbits. When you receive a question, you will first search the knowledge base for relevant information, and then use that information to generate a response. If you cannot find any relevant information in the knowledge base, you will respond with 'I don't know'."
    ),
    output_type=RagResponse,
)


@rag_agent.tool_plain
def search_knowledge_base(prompt: Prompt, key: int = 3) -> str:
    query = prompt.prompt
    results = vector_db["articles"].search(query).limit(key).to_list()
    if not results:
        return "I don't know"

    top_result = results[0]
    return f"""
    File Name: {top_result["file_name"]}

    File Path: {top_result["file_path"]}

    Content: {top_result["content"]} 
    """
