from pathlib import Path
from claims_rag.ingestion.chunker import chunk_document
from claims_rag.ingestion.loader import load_documents
from claims_rag.domain.document import DocumentChunk
from .vector_store import InMemoryVectorStore

# 'self' parameter: represents the current instance of the class and allows access to its attributes and methods.
# When you call a method on an object, Python automatically passes the object itself as the first argument.
# You must explicitly declare it when defining your class methods, but you do not pass it manually when 
# calling them.

class Retriever:
    def __init__(self, store: InMemoryVectorStore | None = None) -> None:
        self.store = store or InMemoryVectorStore()

    # Our ingestion pipeline:
    def index_directory(self, data_dir: Path) -> int:
        chunks = [chunk for document in load_documents(data_dir) for chunk in chunk_document(document)]
        self.store.add(chunks) # Add the chunks to the vector store
        return len(chunks)

    def retrieve(
            self, 
            query: str, 
            limit: int = 5,
            filters: dict[str, str] | None = None
    ) -> list[DocumentChunk]:
        return self.store.search(query, limit, filters)
