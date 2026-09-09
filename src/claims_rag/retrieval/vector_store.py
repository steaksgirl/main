from claims_rag.domain.document import DocumentChunk
from .keyword_search import score


class InMemoryVectorStore:
    def __init__(self) -> None:
        self.chunks: list[DocumentChunk] = []

    def add(self, chunks: list[DocumentChunk]) -> None:
        self.chunks.extend(chunks)

    def search(
            self,
            query: str, 
            limit: int = 5,
            filters: dict[str, str] | None = None
    ) -> list[DocumentChunk]:
        
        candidates = self.chunks

        # If no filters are provided, we consider all chunks as candidates. 
        # If filters are provided, we filter the chunks based on the provided criteria.
        if filters:
            candidates = [
                chunk
                for chunk in self.chunks
                    # all() gives us AND behavior. If we pass multiple filters, all of them must
                    # match for a chunk to be included in the candidates list.
                    if not chunk.metadata
                    or all(
                        # Using get() vs chunk.metadata[key] allows us to avoid KeyError if the key 
                        # doesn't exist in the metadata. It will safely return None.
                        # 'value' here is the chunk's actual value.
                        chunk.metadata.get(key) == value
                        # This is a generator expression that iterates over each key-value pair in 
                        # the filters dictionary.
                        for key, value in filters.items()
                    )
            ]
            
        ranked = sorted(
            candidates, 
            key=lambda chunk: score(query, chunk), 
            reverse=True
        )

        return [
            chunk 
            for chunk in ranked[:limit]
            if score(query, chunk) > 0
        ]
