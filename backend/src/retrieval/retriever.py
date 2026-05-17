# retriever.py
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "ingestion"))
from vector_store import VectorStore

class Retriever:
    
    def __init__(self):
        self.vs = VectorStore()
    
    def retrieve(self, query: str, top_k: int = 3) -> list[dict]:
        return self.vs.search(query, top_k)


if __name__ == "__main__":
    r = Retriever()
    results = r.retrieve("Ai")
    
    for i, res in enumerate(results):
        print(f"\nResult {i+1}:")
        print(f"File: {res['path']}")
        print(f"Score: {res['score']:.4f}")
        print(f"Chunk: {res['chunk'][:150]}")