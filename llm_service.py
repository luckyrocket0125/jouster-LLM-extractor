import openai
import json
import config
from typing import Dict, Any, Optional

class LLMService:
    def __init__(self):
        # Try to get API key from config first, then fallback to hardcoded
        api_key = config.OPENAI_API_KEY or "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"
        
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in environment variables. Please set it in your .env file or environment.")
        
        openai.api_key = api_key
        print(f"✅ OpenAI API key loaded: {api_key[:10]}...")
    
    async def analyze_text(self, text: str) -> Dict[str, Any]:
        """
        Analyze text using OpenAI to extract summary, title, topics, and sentiment
        """
        try:
            prompt = f"""
            Analyze the following text and provide a structured response in JSON format:
            
            Text: "{text}"
            
            Please provide:
            1. A 1-2 sentence summary
            2. A title (if one can be inferred, otherwise null)
            3. Three key topics/themes
            4. Sentiment analysis (positive, neutral, or negative)
            
            Return your response as valid JSON with these exact keys:
            {{
                "summary": "1-2 sentence summary here",
                "title": "title or null",
                "topics": ["topic1", "topic2", "topic3"],
                "sentiment": "positive/neutral/negative"
            }}
            """
            
            response = openai.ChatCompletion.create(
                model=config.OPENAI_MODEL,
                messages=[
                    {"role": "system", "content": "You are a helpful assistant that analyzes text and extracts structured information. Always respond with valid JSON."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=500,
                temperature=0.3
            )
            
            content = response.choices[0].message.content.strip()
            
            # Try to parse JSON response
            try:
                result = json.loads(content)
                return result
            except json.JSONDecodeError:
                # Fallback if JSON parsing fails
                return {
                    "summary": content,
                    "title": None,
                    "topics": ["general"],
                    "sentiment": "neutral"
                }
                
        except Exception as e:
            raise Exception(f"OpenAI API error: {str(e)}")
    
    async def analyze_text_with_fallback(self, text: str) -> Dict[str, Any]:
        """
        Analyze text with fallback for API failures
        """
        try:
            return await self.analyze_text(text)
        except Exception as e:
            # Fallback response for API failures
            return {
                "summary": "Unable to generate summary due to API error",
                "title": None,
                "topics": ["error"],
                "sentiment": "neutral",
                "error": str(e)
            }