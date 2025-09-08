#!/usr/bin/env python3
"""
Simple test to verify the LLMService class exists
"""

print("Testing LLMService import...")

try:
    # Try different import methods
    print("Method 1: Direct import")
    from llm_service import LLMService
    print("✅ Direct import successful")
    
    print("Method 2: Module import then attribute access")
    import llm_service
    print(f"llm_service module: {llm_service}")
    print(f"llm_service dir: {dir(llm_service)}")
    
    if hasattr(llm_service, 'LLMService'):
        print("✅ LLMService found in module")
        llm = llm_service.LLMService()
        print("✅ LLMService instantiated")
    else:
        print("❌ LLMService not found in module")
        
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()