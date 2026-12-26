import os

from dotenv import load_dotenv
from sqlalchemy import URL, create_engine, text

load_dotenv()

engine = create_engine(
    URL.create(
        "postgresql+psycopg",
        username=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
        host=os.environ["POSTGRES_HOST"],
        port=int(os.environ["POSTGRES_PORT"]),
        database=os.environ["POSTGRES_DB"],
    )
)

if __name__ == "__main__":
    with engine.begin() as conn:
        conn.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
        version = conn.scalar(
            text("SELECT extversion FROM pg_extension WHERE extname = 'vector'")
        )
        print("Connected! pgvector version:", version)
