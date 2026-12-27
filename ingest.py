from pathlib import Path

from sqlalchemy import delete
from sqlalchemy.orm import Session

from db import engine
from embeddings import embed_documents
from models import Chunk
from pdf_chunks import load_chunks


def make_title(filename):
    # "01_vacation_policy.pdf" -> "Vacation Policy"
    return Path(filename).stem.split("_", 1)[1].replace("_", " ").title()


chunks = load_chunks()
print(f"Embedding {len(chunks)} chunks...")
vectors = embed_documents(
    [(make_title(chunk["source"]), chunk["content"]) for chunk in chunks]
)
rows = [
    Chunk(**chunk, embedding=vector)
    for chunk, vector in zip(chunks, vectors, strict=True)
]

with Session(engine) as session:
    session.execute(delete(Chunk))
    session.add_all(rows)
    session.commit()

print("Saved:", len(rows))
