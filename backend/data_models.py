from dotenv import load_dotenv
from pydantic import BaseModel, Field
from lancedb.embeddings import get_registry
from lancedb.pydantic import LanceModel, Vector

load_dotenv()

embedding_model = get_registry().get("gemini-text").create(name="gemini-embedding-001")
embedding_dimensions = 3072


class Article(LanceModel):
    id: str
    file_path: str
    file_name: str
    content: str = embedding_model.SourceField()
    embedding: Vector(embedding_dimensions) = embedding_model.VectorField()


class Prompt(BaseModel):
    prompt: str = Field(description="The prompt to generate a response for.")


class RagResponse(BaseModel):
    file_name: str = Field(description="The name of the file that contains the relevant information.")
    file_path: str = Field(description="The path to the file that contains the relevant information.")
    answer: str = Field(description="The content of the file that contains the relevant information.")
