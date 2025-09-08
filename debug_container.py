#!/usr/bin/env python3
"""
Debug script to run inside Docker container
"""

import os
import sys

print("=== Docker Container Debug Info ===")
print(f"Python version: {sys.version}")
print(f"Python path: {sys.path}")
print(f"Current working directory: {os.getcwd()}")
print(f"Files in current directory: {os.listdir('.')}")

print("\n=== Testing Imports ===")
try:
    import config
    print("✅ config imported")
except Exception as e:
    print(f"❌ config import failed: {e}")

try:
    import database
    print("✅ database imported")
except Exception as e:
    print(f"❌ database import failed: {e}")

try:
    import models
    print("✅ models imported")
except Exception as e:
    print(f"❌ models import failed: {e}")

try:
    import keyword_extractor
    print("✅ keyword_extractor imported")
except Exception as e:
    print(f"❌ keyword_extractor import failed: {e}")

try:
    from llm_service import LLMService
    print("✅ LLMService imported")
except Exception as e:
    print(f"❌ LLMService import failed: {e}")

try:
    import api
    print("✅ api imported")
except Exception as e:
    print(f"❌ api import failed: {e}")

print("\n=== Environment Variables ===")
print(f"OPENAI_API_KEY: {'SET' if os.getenv('OPENAI_API_KEY') else 'NOT SET'}")
print(f"DATABASE_URL: {os.getenv('DATABASE_URL', 'NOT SET')}")

print("\n=== File Contents Check ===")
try:
    with open('llm_service.py', 'r') as f:
        content = f.read()
        if 'class LLMService:' in content:
            print("✅ LLMService class found in llm_service.py")
        else:
            print("❌ LLMService class NOT found in llm_service.py")
except Exception as e:
    print(f"❌ Could not read llm_service.py: {e}")