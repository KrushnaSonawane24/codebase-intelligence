from sentence_transformers import SentenceTransformer
from chunker import chunk_files
from loader import load_files

model = SentenceTransformer("BAAI/bge-small-en-v1.5")

def embed_chunks(chunks: list[dict]) -> list[dict]:
        texts = [c ["chunk"] for c in chunks]
        vectors = model.encode(texts ,show_progress_bar=True)
        
        for i , chunk in enumerate(chunks):
            chunk["embedding"] = vectors[i].tolist()
            
        return chunks
    

if __name__ =="__main__":
    import sys
    directory  = sys.argv[1] if len(sys.argv)>1 else "."
    
    files = load_files(directory)
    chunks = chunk_files(files)
    embedded = embed_chunks(chunks)
    
    
    print(f"Total chunks embedded: {len(embedded)}")
    print(f"Vector size: {len(embedded[0]['embedding'])}")
    print(f"First 5 values: {embedded[0]['embedding'][:5]}")