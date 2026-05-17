from fastapi import APIRouter
from pathlib import Path
import os
from dotenv import load_dotenv
load_dotenv() 
from api.schemas import QueryRequest,QueryResponse,IndexRequest,IndexResponse
from agent.chian import CodebaseChain
from ingestion.loader import load_files
from ingestion.chunker import chunk_files
from ingestion.embedder import embed_chunks
from retrieval.vector_store import VectorStore

router = APIRouter()



@router.post("/index", response_model=IndexResponse)
async def index_repository(request: IndexRequest):
    files = load_files(request.repo_path)
    chunk=chunk_files(files)
    embedded =embed_chunks(chunk)
    
    vs=VectorStore()
    vs.store(embedded)
    
    
    
    return IndexResponse(
        massage="Indexing complete",
        chunks_indexed=len(embedded),
        files_processed=len(files)
        
        
            
            
    )

@router.post("/query",response_model=QueryResponse)
async def query_codebase(request: QueryRequest):
    chain = CodebaseChain(groq_api_key=os.getenv("GROQ_API_KEY"))
    result = chain.answer(request.question)
    
    return QueryResponse(
        answer= result["answer"],
        source=result["sources"]
        
        
        
    )

