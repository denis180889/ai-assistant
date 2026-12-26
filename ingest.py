from pathlib import Path

from sqlalchemy import delete
from sqlalchemy.orm import Session

from db import engine
from embeddings import embed_document
from models import Chunk
from pdf_chunks import load_chunks


def make_title(filename):
    # "01_vacation_policy.pdf" -> "Vacation Policy"
    return Path(filename).stem.split("_", 1)[1].replace("_", " ").title()


rows = []
chunks = load_chunks()
for number, chunk in enumerate(chunks, start=1):
    vector = embed_document(make_title(chunk["source"]), chunk["content"])
    rows.append(Chunk(**chunk, embedding=vector))
    print(f"{number}/{len(chunks)} {chunk['source']}")

with Session(engine) as session:
    session.execute(delete(Chunk))
    session.add_all(rows)
    session.commit()

print("Saved:", len(rows))
