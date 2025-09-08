from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class TextAnalysisRequest(BaseModel):
    text: str

class TextAnalysisResponse(BaseModel):
    id: int
    summary: str
    title: Optional[str]
    topics: List[str]
    sentiment: str
    keywords: List[str]
    created_at: datetime

class SearchRequest(BaseModel):
    topic: Optional[str] = None
    keyword: Optional[str] = None

class AnalysisResult(BaseModel):
    id: int
    original_text: str
    summary: str
    title: Optional[str]
    topics: List[str]
    sentiment: str
    keywords: List[str]
    created_at: datetime