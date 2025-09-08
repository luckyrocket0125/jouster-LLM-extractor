#!/usr/bin/env python3
"""
LLM Knowledge Extractor - Main Application Entry Point

This application provides both API and web interface for analyzing text
using OpenAI and extracting structured knowledge.
"""

import uvicorn
import config
from api import app

if __name__ == "__main__":
    print(f"🚀 Starting {config.APP_TITLE} v{config.APP_VERSION}")
    
    # Test imports first
    try:
        print("🔍 Testing imports...")
        import api
        print("✅ All imports successful")
    except Exception as e:
        print(f"❌ Import error: {e}")
        print("💡 Try running: python test_imports.py")
        exit(1)
    
    print("📝 Features:")
    print("  - Text analysis with OpenAI")
    print("  - Keyword extraction")
    print("  - Sentiment analysis")
    print("  - Topic extraction")
    print("  - SQLite storage")
    print("  - REST API + Web UI")
    print("\n🌐 Access the application at: http://localhost:8000")
    print("📚 API docs available at: http://localhost:8000/docs")
    
    # Check API key
    if config.OPENAI_API_KEY:
        print("✅ OPENAI_API_KEY is configured")
    else:
        print("⚠️  OPENAI_API_KEY not found - set it in your .env file!")
    
    uvicorn.run(
        "api:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )