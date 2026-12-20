from dataclasses import dataclass
from pathlib import Path

SUPPORTED = {".md", ".txt"}


@dataclass
class Document:
    source: str
    text: str


def load_documents(folder: Path) -> list[Document]:
    docs: list[Document] = []
    for path in sorted(folder.iterdir()):
        if not path.is_file() or path.suffix not in SUPPORTED:
            continue

        text_read = path.read_text(encoding="utf-8")

        if not text_read.strip():
            continue

        docs.append(Document(source=path.name, text=text_read))

    return docs


if __name__ == "__main__":
    for doc in load_documents(Path("docs")):
        print(f"{doc.source}: {len(doc.text)} caracters")
