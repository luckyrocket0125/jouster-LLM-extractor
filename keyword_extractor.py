import spacy
import re
from collections import Counter
from typing import List

class KeywordExtractor:
    def __init__(self):
        try:
            # Try to load the English model
            self.nlp = spacy.load("en_core_web_sm")
        except OSError:
            # Fallback to basic processing if spaCy model not available
            self.nlp = None
    
    def extract_keywords(self, text: str, top_n: int = 3) -> List[str]:
        """
        Extract the most frequent nouns from text
        """
        if not text or not text.strip():
            return []
        
        if self.nlp:
            return self._extract_with_spacy(text, top_n)
        else:
            return self._extract_with_regex(text, top_n)
    
    def _extract_with_spacy(self, text: str, top_n: int) -> List[str]:
        """Extract keywords using spaCy NLP model"""
        doc = self.nlp(text)
        
        # Filter for nouns and proper nouns, exclude common words
        stop_words = {"the", "a", "an", "and", "or", "but", "in", "on", "at", "to", "for", "of", "with", "by"}
        nouns = []
        
        for token in doc:
            if (token.pos_ in ["NOUN", "PROPN"] and 
                token.is_alpha and 
                len(token.text) > 2 and 
                token.text.lower() not in stop_words and
                not token.is_stop):
                nouns.append(token.lemma_.lower())
        
        # Count frequency and return top N
        noun_counts = Counter(nouns)
        return [word for word, count in noun_counts.most_common(top_n)]
    
    def _extract_with_regex(self, text: str, top_n: int) -> List[str]:
        """Fallback keyword extraction using regex patterns"""
        # Simple regex-based noun extraction (basic approach)
        words = re.findall(r'\b[A-Za-z]{3,}\b', text.lower())
        
        # Common stop words to filter out
        stop_words = {
            "the", "and", "for", "are", "but", "not", "you", "all", "can", "had", "her", "was", "one", "our", "out", "day", "get", "has", "him", "his", "how", "its", "may", "new", "now", "old", "see", "two", "way", "who", "boy", "did", "man", "men", "put", "say", "she", "too", "use"
        }
        
        # Filter out stop words and count
        filtered_words = [word for word in words if word not in stop_words]
        word_counts = Counter(filtered_words)
        
        return [word for word, count in word_counts.most_common(top_n)]