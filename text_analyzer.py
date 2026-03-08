"""
Text analysis utilities
"""
import logging
from typing import List

logger = logging.getLogger(__name__)


class TextAnalyzer:
    """Utilities for text analysis"""
    
    @staticmethod
    def analyze_code(code: str, question: str, llm_response: str) -> dict:
        """
        Analyze code with LLM response
        
        Args:
            code: Code to analyze
            question: Question about the code
            llm_response: LLM's response
            
        Returns:
            Analysis results
        """
        return {
            "code": code,
            "question": question,
            "analysis": llm_response,
            "code_length": len(code),
            "lines": len(code.split("\\n")),
        }
    
    @staticmethod
    def summarize_text(text: str, summary: str) -> dict:
        """
        Summarize text using LLM
        
        Args:
            text: Original text
            summary: Generated summary
            
        Returns:
            Summarization results
        """
        original_words = len(text.split())
        summary_words = len(summary.split())
        
        return {
            "original_text": text,
            "summary": summary,
            "original_length": len(text),
            "summary_length": len(summary),
            "original_words": original_words,
            "summary_words": summary_words,
            "compression_ratio": summary_words / original_words if original_words > 0 else 0,
        }
    
    @staticmethod
    def extract_keywords(text: str) -> List[str]:
        """
        Extract simple keywords from text (word frequency based)
        
        Args:
            text: Input text
            
        Returns:
            List of keywords
        """
        import re
        from collections import Counter
        
        # Simple tokenization
        words = re.findall(r"\\b\\w+\\b", text.lower())
        
        # Filter common stop words
        stop_words = {
            "the", "a", "an", "and", "or", "but", "in", "on", "at", "to", "for",
            "of", "with", "by", "from", "is", "are", "was", "were", "be", "been",
            "that", "this", "which", "who", "where", "when", "why", "how",
        }
        
        filtered = [w for w in words if w not in stop_words and len(w) > 2]
        
        # Get most common
        counter = Counter(filtered)
        return [word for word, _ in counter.most_common(10)]
    
    @staticmethod
    def calculate_text_stats(text: str) -> dict:
        """
        Calculate text statistics
        
        Args:
            text: Input text
            
        Returns:
            Text statistics
        """
        words = text.split()
        sentences = text.split(".")
        
        return {
            "character_count": len(text),
            "word_count": len(words),
            "sentence_count": len([s for s in sentences if s.strip()]),
            "avg_word_length": sum(len(w) for w in words) / len(words) if words else 0,
            "avg_sentence_length": len(words) / len([s for s in sentences if s.strip()]) if sentences else 0,
        }
