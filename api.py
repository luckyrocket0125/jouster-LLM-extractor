from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from typing import List, Optional
import database
import models
from llm_service import LLMService
from keyword_extractor import KeywordExtractor
from datetime import datetime

app = FastAPI(title="LLM Knowledge Extractor", version="1.0.0")

# Initialize services (lazy initialization)
llm = None
keyword_ext = None

def get_llm_service():
    global llm
    if llm is None:
        llm = LLMService()
    return llm

def get_keyword_extractor():
    global keyword_ext
    if keyword_ext is None:
        keyword_ext = KeywordExtractor()
    return keyword_ext

@app.on_event("startup")
async def startup_event():
    """Initialize database on startup"""
    database.init_db()

@app.post("/analyze", response_model=models.TextAnalysisResponse)
async def analyze_text(
    request: models.TextAnalysisRequest,
    db: Session = Depends(database.get_db)
):
    """
    Analyze text and store the results
    """
    # Handle empty input
    if not request.text or not request.text.strip():
        raise HTTPException(status_code=400, detail="Text input cannot be empty")
    
    try:
        # Get LLM analysis
        try:
            llm_service = get_llm_service()
            llm_result = await llm_service.analyze_text_with_fallback(request.text)
        except ValueError as e:
            if "OPENAI_API_KEY" in str(e):
                raise HTTPException(status_code=500, detail="OpenAI API key not configured. Please set OPENAI_API_KEY in your environment.")
            else:
                raise HTTPException(status_code=500, detail=f"LLM service error: {str(e)}")
        
        # Extract keywords using our custom implementation
        keyword_service = get_keyword_extractor()
        keywords = keyword_service.extract_keywords(request.text, top_n=3)
        
        # Create database record
        analysis = database.Analysis(
            original_text=request.text,
            summary=llm_result.get("summary", "No summary available"),
            title=llm_result.get("title"),
            topics=llm_result.get("topics", []),
            sentiment=llm_result.get("sentiment", "neutral"),
            keywords=keywords
        )
        
        db.add(analysis)
        db.commit()
        db.refresh(analysis)
        
        return models.TextAnalysisResponse(
            id=analysis.id,
            summary=analysis.summary,
            title=analysis.title,
            topics=analysis.topics,
            sentiment=analysis.sentiment,
            keywords=analysis.keywords,
            created_at=analysis.created_at
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")

@app.get("/search", response_model=List[models.AnalysisResult])
async def search_analyses(
    topic: Optional[str] = Query(None, description="Search by topic"),
    keyword: Optional[str] = Query(None, description="Search by keyword"),
    db: Session = Depends(database.get_db)
):
    """
    Search stored analyses by topic or keyword
    """
    query = db.query(database.Analysis)
    
    if topic:
        # Search in topics (case-insensitive)
        query = query.filter(database.Analysis.topics.contains([topic.lower()]))
    
    if keyword:
        # Search in keywords (case-insensitive)
        query = query.filter(database.Analysis.keywords.contains([keyword.lower()]))
    
    analyses = query.order_by(database.Analysis.created_at.desc()).all()
    
    return [
        models.AnalysisResult(
            id=analysis.id,
            original_text=analysis.original_text,
            summary=analysis.summary,
            title=analysis.title,
            topics=analysis.topics,
            sentiment=analysis.sentiment,
            keywords=analysis.keywords,
            created_at=analysis.created_at
        )
        for analysis in analyses
    ]

@app.get("/analyses", response_model=List[models.AnalysisResult])
async def get_all_analyses(
    limit: int = Query(10, description="Number of analyses to return"),
    db: Session = Depends(database.get_db)
):
    """
    Get all stored analyses (with limit)
    """
    analyses = db.query(database.Analysis).order_by(database.Analysis.created_at.desc()).limit(limit).all()
    
    return [
        models.AnalysisResult(
            id=analysis.id,
            original_text=analysis.original_text,
            summary=analysis.summary,
            title=analysis.title,
            topics=analysis.topics,
            sentiment=analysis.sentiment,
            keywords=analysis.keywords,
            created_at=analysis.created_at
        )
        for analysis in analyses
    ]

@app.get("/", response_class=HTMLResponse)
async def web_interface():
    """
    Serve the web interface
    """
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>LLM Knowledge Extractor</title>
        <style>
            body {
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                max-width: 1200px;
                margin: 0 auto;
                padding: 20px;
                background-color: #f5f5f5;
            }
            .container {
                background: white;
                padding: 30px;
                border-radius: 10px;
                box-shadow: 0 2px 10px rgba(0,0,0,0.1);
                margin-bottom: 20px;
            }
            h1 {
                color: #333;
                text-align: center;
                margin-bottom: 30px;
            }
            .form-group {
                margin-bottom: 20px;
            }
            label {
                display: block;
                margin-bottom: 5px;
                font-weight: 600;
                color: #555;
            }
            textarea, input {
                width: 100%;
                padding: 12px;
                border: 2px solid #ddd;
                border-radius: 5px;
                font-size: 14px;
                box-sizing: border-box;
            }
            textarea {
                height: 150px;
                resize: vertical;
            }
            button {
                background: #005bef;
                color: white;
                padding: 12px 24px;
                border: none;
                border-radius: 5px;
                cursor: pointer;
                font-size: 16px;
                margin-right: 10px;
            }
            button:hover {
                background: #0078b3;
            }
            .search-controls {
                display: flex;
                gap: 10px;
                align-items: end;
            }
            .search-controls input {
                flex: 1;
            }
            .result {
                background: #f8f9fa;
                padding: 15px;
                border-radius: 3px;
                margin: 20px 0;
            }
            .result h3 {
                margin-top: 0;
                color: #333;
            }
            .metadata {
                display: flex;
                flex-wrap: wrap;
                gap: 10px;
                margin: 10px 0;
            }
            .tag {
                background: #e9ecef;
                padding: 4px 8px;
                border-radius: 3px;
                font-size: 12px;
                color: #495057;
            }
            .sentiment {
                font-weight: bold;
            }
            .sentiment.positive { color: #28a745; }
            .sentiment.neutral { color: #6c757d; }
            .sentiment.negative { color: #dc3545; }
            .loading {
                text-align: center;
                color: #666;
                font-style: italic;
            }
            .error {
                background: #f8d7da;
                color: #721c24;
                padding: 10px;
                border-radius: 5px;
                margin: 10px 0;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>LLM Knowledge Extractor</h1>
            
            <div class="form-group">
                <label for="textInput">Enter text to analyze:</label>
                <textarea id="textInput" placeholder="article, blog post, or any text here..."></textarea>
            </div>
            
            <button onclick="analyzeText()">Analyze</button>
            <button onclick="clearResults()">Clear</button>
            
            <div id="loading" class="loading" style="display: none;">Analyzing text...</div>
            <div id="error" class="error" style="display: none;"></div>
            <div id="results"></div>
        </div>
        
        <div class="container">
            <h2>Search Past Analyses</h2>
            
            <div class="search-controls">
                <div class="form-group">
                    <label for="topicSearch">Search by Topic:</label>
                    <input type="text" id="topicSearch" placeholder="Enter topic...">
                </div>
                <div class="form-group">
                    <label for="keywordSearch">Search by Keyword:</label>
                    <input type="text" id="keywordSearch" placeholder="Enter keyword...">
                </div>
                <div class="form-group">
                    <button onclick="searchAnalyses()">Search</button>
                    <button onclick="loadAllAnalyses()">Show All</button>
                </div>
            </div>
            
            <div id="searchResults"></div>
        </div>

        <script>
            async function analyzeText() {
                const text = document.getElementById('textInput').value.trim();
                if (!text) {
                    showError('Please enter some text to analyze');
                    return;
                }
                
                showLoading(true);
                hideError();
                
                try {
                    const response = await fetch('/analyze', {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json',
                        },
                        body: JSON.stringify({ text: text })
                    });
                    
                    if (!response.ok) {
                        const error = await response.json();
                        throw new Error(error.detail || 'Analysis failed');
                    }
                    
                    const result = await response.json();
                    displayResult(result);
                    document.getElementById('textInput').value = '';
                    
                } catch (error) {
                    showError('Error: ' + error.message);
                } finally {
                    showLoading(false);
                }
            }
            
            async function searchAnalyses() {
                const topic = document.getElementById('topicSearch').value.trim();
                const keyword = document.getElementById('keywordSearch').value.trim();
                
                if (!topic && !keyword) {
                    showError('Please enter a topic or keyword to search');
                    return;
                }
                
                try {
                    const params = new URLSearchParams();
                    if (topic) params.append('topic', topic);
                    if (keyword) params.append('keyword', keyword);
                    
                    const response = await fetch('/search?' + params);
                    if (!response.ok) {
                        throw new Error('Search failed');
                    }
                    
                    const results = await response.json();
                    displaySearchResults(results);
                    
                } catch (error) {
                    showError('Search error: ' + error.message);
                }
            }
            
            async function loadAllAnalyses() {
                try {
                    const response = await fetch('/analyses?limit=20');
                    if (!response.ok) {
                        throw new Error('Failed to load analyses');
                    }
                    
                    const results = await response.json();
                    displaySearchResults(results);
                    
                } catch (error) {
                    showError('Error loading analyses: ' + error.message);
                }
            }
            
            function displayResult(result) {
                const resultsDiv = document.getElementById('results');
                resultsDiv.innerHTML = `
                    <div class="result">
                        <h3>${result.title || 'Analysis Result'}</h3>
                        <p><strong>Summary:</strong> ${result.summary}</p>
                        <div class="metadata">
                            <span class="tag">Sentiment: <span class="sentiment ${result.sentiment}">${result.sentiment}</span></span>
                            <span class="tag">Topics: ${result.topics.join(', ')}</span>
                            <span class="tag">Keywords: ${result.keywords.join(', ')}</span>
                        </div>
                    </div>
                `;
            }
            
            function displaySearchResults(results) {
                const resultsDiv = document.getElementById('searchResults');
                
                if (results.length === 0) {
                    resultsDiv.innerHTML = '<p>No analyses found.</p>';
                    return;
                }
                
                resultsDiv.innerHTML = results.map(result => `
                    <div class="result">
                        <h3>${result.title || 'Untitled Analysis'}</h3>
                        <p><strong>Summary:</strong> ${result.summary}</p>
                        <p><strong>Original Text:</strong> ${result.original_text.substring(0, 200)}${result.original_text.length > 200 ? '...' : ''}</p>
                        <div class="metadata">
                            <span class="tag">Sentiment: <span class="sentiment ${result.sentiment}">${result.sentiment}</span></span>
                            <span class="tag">Topics: ${result.topics.join(', ')}</span>
                            <span class="tag">Keywords: ${result.keywords.join(', ')}</span>
                            <span class="tag">Date: ${new Date(result.created_at).toLocaleString()}</span>
                        </div>
                    </div>
                `).join('');
            }
            
            function showLoading(show) {
                document.getElementById('loading').style.display = show ? 'block' : 'none';
            }
            
            function showError(message) {
                const errorDiv = document.getElementById('error');
                errorDiv.textContent = message;
                errorDiv.style.display = 'block';
            }
            
            function hideError() {
                document.getElementById('error').style.display = 'none';
            }
            
            function clearResults() {
                document.getElementById('results').innerHTML = '';
                document.getElementById('searchResults').innerHTML = '';
                hideError();
            }
            
            // Load all analyses on page load
            window.onload = function() {
                loadAllAnalyses();
            };
        </script>
    </body>
    </html>
    """