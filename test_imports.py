#!/usr/bin/env python3
"""
Test script to verify all imports work correctly
"""

def test_imports():
    try:
        print("Testing imports...")
        
        import config
        print("✅ config imported successfully")
        
        import database
        print("✅ database imported successfully")
        
        import models
        print("✅ models imported successfully")
        
        import keyword_extractor
        print("✅ keyword_extractor imported successfully")
        
        from llm_service import LLMService
        print("✅ llm_service imported successfully")
        
        # Test class instantiation
        try:
            keyword_ext = keyword_extractor.KeywordExtractor()
            print("✅ KeywordExtractor instantiated successfully")
        except Exception as e:
            print(f"❌ KeywordExtractor instantiation failed: {e}")
        
        try:
            llm = LLMService()
            print("✅ LLMService instantiated successfully")
        except Exception as e:
            print(f"❌ LLMService instantiation failed: {e}")
        
        import api
        print("✅ api imported successfully")
        
        print("\n🎉 All imports successful!")
        return True
        
    except Exception as e:
        print(f"❌ Import failed: {e}")
        return False

if __name__ == "__main__":
    test_imports()