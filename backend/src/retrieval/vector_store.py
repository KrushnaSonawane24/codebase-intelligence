# vector_store.py
# Kaam: chunks ChromaDB mein save karna aur search karna

import chromadb

CHROMA_PATH = "C:/Users/krushna sonawane/OneDrive/Desktop/AI_Hack/codebase-intelligence/backend/chroma_db"

class VectorStore:
    def __init__(self, db_path: str = CHROMA_PATH):
        self.client = chromadb.PersistentClient(path=db_path)
        
        # Collection — ek baar banao, baar baar use karo
        self.collection = self.client.get_or_create_collection(
            name="codebase"
        )
        print(f"VectorStore ready — {db_path}")
    
    def store(self, chunks: list[dict]) -> None:
        # Chunks se alag alag cheezein nikalo
        texts      = [c["chunk"]     for c in chunks]
        embeddings = [c["embedding"] for c in chunks]
        metadatas  = [{"path": c["path"], 
                       "chunk_index": c["chunk_index"]} 
                      for c in chunks]
        ids        = [f"{c['path']}_{c['chunk_index']}" 
                      for c in chunks]
        
        # ChromaDB mein save karo
        self.collection.add(
            documents=texts,
            embeddings=embeddings,
            metadatas=metadatas,
            ids=ids
        )
        print(f"Saved: {len(chunks)} chunks")
    
    def search(self, query: str, top_k: int = 3) -> list[dict]:
        # Query se similar chunks dhundho
        results = self.collection.query(
            query_texts=[query],
            n_results=top_k
        )
        
        # Clean output banao
        output = []
        for i, doc in enumerate(results["documents"][0]):
            output.append({
                "chunk": doc,
                "path": results["metadatas"][0][i]["path"],
                "score": results["distances"][0][i]
            })
        
        return output


if __name__ == "__main__":
    import sys
    
    # Ingestion pipeline — sab ek saath
    from loader import load_files
    from chunker import chunk_files
    from embedder import embed_chunks
    
    directory = sys.argv[1] if len(sys.argv) > 1 else "."
    
    # Step 1 — files padho
    print("Loading files...")
    files = load_files(directory)
    print(f"Files: {len(files)}")
    
    # Step 2 — chunks banao
    print("Chunking...")
    chunks = chunk_files(files)
    print(f"Chunks: {len(chunks)}")
    
    # Step 3 — embed karo
    print("Embedding...")
    embedded = embed_chunks(chunks)
    
    # Step 4 — save karo
    print("Saving to ChromaDB...")
    vs = VectorStore()
    vs.store(embedded)
    
    # Step 5 — test search
    print("\nTest search: 'authentication'")
    results = vs.search("api")
    for r in results:
        print(f"\nFile: {r['path']}")
        print(f"Score: {r['score']:.4f}")
        print(f"Chunk: {r['chunk'][:100]}...")