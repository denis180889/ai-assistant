from pathlib import Path

from pypdf import PdfReader


def split_text(text, size=800, overlap=100):
    pieces = []
    start = 0
    while start < len(text):
        pieces.append(text[start : start + size])
        if start + size >= len(text):
            break
        start += size - overlap
    return pieces


def load_chunks(folder="data"):
    chunks = []
    for path in sorted(Path(folder).glob("*.pdf")):
        for page_number, page in enumerate(PdfReader(path).pages, start=1):
            for piece in split_text(page.extract_text()):
                chunks.append(
                    {"source": path.name, "page": page_number, "content": piece}
                )
    return chunks


if __name__ == "__main__":
    chunks = load_chunks()
    print("Chunks:", len(chunks))
    print(chunks[0])