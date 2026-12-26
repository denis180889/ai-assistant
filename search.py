from sqlalchemy import select
from sqlalchemy.orm import Session

from db import engine
from embeddings import embed_question
from models import Chunk


def search(question, limit=5):
    distance = Chunk.embedding.cosine_distance(embed_question(question))
    query = select(Chunk, distance).order_by(distance).limit(limit)
    with Session(engine) as session:
        return session.execute(query).all()


if __name__ == "__main__":
    for chunk, distance in search(input("Question: ")):
        print(f"\n{distance:.3f}  {chunk.source}, page {chunk.page}")
        print(chunk.content[:200])
