#!/usr/bin/env python3
"""
Setup script for LLM Knowledge Extractor
"""

import subprocess
import sys
import os

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔧 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e.stderr}")
        return False

def main():
    print("🚀 Setting up LLM Knowledge Extractor...")
    
    # Install Python dependencies
    if not run_command("pip install -r requirements.txt", "Installing Python dependencies"):
        return False
    
    # Download spaCy model
    if not run_command("python -m spacy download en_core_web_sm", "Downloading spaCy English model"):
        print("⚠️  spaCy model download failed, but the app will work with fallback keyword extraction")
    
    # Check for OpenAI API key
    if not os.getenv("OPENAI_API_KEY"):
        print("\n⚠️  WARNING: OPENAI_API_KEY not found in environment variables!")
        print("   Please set it with: export OPENAI_API_KEY='your_key_here'")
        print("   Or create a .env file with: OPENAI_API_KEY=your_key_here")
    else:
        print("✅ OPENAI_API_KEY found in environment")
    
    print("\n🎉 Setup complete!")
    print("   Run the app with: python main.py")
    print("   Access at: http://localhost:8000")

if __name__ == "__main__":
    main()