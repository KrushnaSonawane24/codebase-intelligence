from pydantic import BaseModel

class QueryRequest(BaseModel):
    question : str


class QueryResponse(BaseModel):
    answer:str
    source:list[str]
    
class IndexRequest(BaseModel):
    repo_path:str
    

class IndexResponse(BaseModel):
    massage:str
    chunks_indexed: int
    files_processed: int




