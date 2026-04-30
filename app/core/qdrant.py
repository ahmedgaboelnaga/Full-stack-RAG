from os import path
import shutil
from pathlib import Path

from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct

qdrant_data_dir = Path("../../qdrant_data")
shutil.rmtree(qdrant_data_dir, ignore_errors=True)

client = QdrantClient(path=str(qdrant_data_dir), prefer_grpc=True)

client.create_collection(
    collection_name="documents",
    vectors_config=VectorParams(size=1536, distance=Distance.COSINE),
)
