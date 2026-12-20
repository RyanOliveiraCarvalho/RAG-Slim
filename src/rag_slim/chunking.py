from dataclasses import dataclass
from pathlib import Path

from rag_slim.documents import Document, load_documents


@dataclass
class Chunk:
    id: str
    source: str
    text: str


def split_text(text: str, size: int = 800, overlap: int = 100) -> list[str]:
    if overlap >= size:
        raise ValueError("overlap must be smaller than size")
    pieces: list[str] = []
    start = 0

    while start < len(text):
        end = start + size

        if end < len(text):
            window = text[start:end]
            cut = max(window.rfind("\n\n"), window.rfind(". "))

            if cut >= overlap:
                end = start + cut + 1

        piece = text[start:end].strip()
        if piece:
            pieces.append(piece)

        if end >= len(text):
            break
        start = end - overlap

    return pieces


def chunk_documents(docs: list[Document], size: int = 800, overlap: int = 100) -> list[Chunk]:
    chunks: list[Chunk] = []
    for doc in docs:
        for i, piece in enumerate(split_text(doc.text, size, overlap)):
            chunks.append(Chunk(id=f"{doc.source}#{i}", source=doc.source, text=piece))
    return chunks


if __name__ == "__main__":
    chunks = chunk_documents(load_documents(Path("docs")))
    for chunk in chunks:
        print(f"--- {chunk.id} ({len(chunk.text)} characters)")
        print(chunk.text)
        print()
    print(f"Total: {len(chunks)} chunks")