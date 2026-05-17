# chunker.py
# Kaam: files ki list leta hai, chunks return karta hai

from loader import load_files

def chunk_files(files: list[dict], chunk_size: int = 40) -> list[dict]:
    all_chunks = []
    
    for file in files:
        lines = file["content"].splitlines()
        
        for i in range(0, len(lines), chunk_size):
            chunk_text = "\n".join(lines[i:i + chunk_size])
            
            if chunk_text.strip():
                all_chunks.append({
                    "path": file["path"],
                    "chunk_index": i // chunk_size,
                    "chunk": chunk_text
                })
    
    return all_chunks


if __name__ == "__main__":
    import sys
    directory = sys.argv[1] if len(sys.argv) > 1 else "."
    
    files = load_files(directory)
    chunks = chunk_files(files)
    
    print(f"Files: {len(files)}")
    print(f"Total chunks: {len(chunks)}")
    print(f"\nfirst chunk-------- — {chunks[0]['path']}:")
    print(chunks[0]['chunk'])   