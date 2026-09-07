from pathlib import Path
from claims_rag.domain.document import Document


def parse_metadata(text: str) -> tuple[dict[str, str], str]:
    lines = text.splitlines()

    if not lines or lines[0].strip() != "---":
        return {}, text

    try:
        end = lines.index("---", 1)
    except ValueError:
        return {}, text

    metadata = {}

    for line in lines[1:end]:
        if ":" in line:
            key, value = line.split(":", 1)
            metadata[key.strip()] = value.strip()

    content = "\n".join(lines[end + 1:]).strip()

    return metadata, content


def load_documents(data_dir: Path) -> list[Document]:

    documents: list[Document] = []

    for path in data_dir.glob("**/*.txt"):
        category = path.parent.name
        raw_text = path.read_text(encoding="utf-8")

        metadata, content = parse_metadata(raw_text)

        documents.append(
            Document(
                document_id=path.stem,
                source_path=path,
                content=content,
                category=category,
                metadata=metadata,
            )
        )

    return documents
