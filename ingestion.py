import time
from pathlib import Path
import lancedb
from backend.constants import DATA_PATH, VECTOR_DATABASE_PATH
from backend.data_models import Article


def setup_database(path):
    db = lancedb.connect(path)
    db.create_table("articles", schema=Article, exist_ok=True)
    return db


def ingest_article(table, article_path: Path):
    with open(article_path, "r", encoding="utf-8") as f:
        content = f.read()
    doc_id = article_path.stem
    table.delete(f"id == {doc_id!r}")

    table.add(
        [
            {
                "id": doc_id,
                "file_path": str(article_path),
                "file_name": article_path.stem,
                "content": content,
            }
        ]
    )
    print(table.to_pandas())
    time.sleep(30)


def ingest_articles(table, articles_dir: Path):
    for article_file in articles_dir.glob("*.txt"):
        ingest_article(table, article_file)


if __name__ == "__main__":
    vector_db = setup_database(VECTOR_DATABASE_PATH)
    ingest_articles(vector_db["articles"], DATA_PATH / "txt")
