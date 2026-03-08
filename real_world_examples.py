"""
REAL-WORLD EXAMPLES: Using Local LLM for Practical Tasks
"""

import requests
import json
from typing import List, Dict

API_URL = "http://localhost:8000"


# ============================================================================
# USE CASE 1: Content Generator for Blogging
# ============================================================================

class ContentGenerator:
    """Generate blog content using the LLM"""
    
    def __init__(self, api_url: str = API_URL):
        self.api_url = api_url
    
    def generate_blog_intro(self, topic: str, tone: str = "professional") -> str:
        """Generate an introduction for a blog post"""
        
        prompt = f"""Write a compelling introduction for a blog post about '{topic}' 
in a {tone} tone. Make it engaging and 3-4 sentences."""
        
        response = requests.post(
            f"{self.api_url}/generate",
            json={
                "prompt": prompt,
                "max_tokens": 150,
                "temperature": 0.7
            }
        )
        
        if response.status_code == 200:
            return response.json()["generated_text"]
        return None
    
    def generate_blog_outline(self, topic: str) -> str:
        """Generate an outline for a blog post"""
        
        prompt = f"""Create a detailed outline for a blog post about '{topic}'. 
Include 5-7 main sections with sub-points."""
        
        response = requests.post(
            f"{self.api_url}/generate",
            json={
                "prompt": prompt,
                "max_tokens": 200,
                "temperature": 0.5
            }
        )
        
        if response.status_code == 200:
            return response.json()["generated_text"]
        return None


# ============================================================================
# USE CASE 2: Code Helper - Suggest Improvements
# ============================================================================

class CodeHelper:
    """Help with code reviews and improvements"""
    
    def __init__(self, api_url: str = API_URL):
        self.api_url = api_url
    
    def suggest_improvements(self, code: str, language: str = "python") -> str:
        """Suggest code improvements"""
        
        response = requests.post(
            f"{self.api_url}/analyze",
            json={
                "code": code,
                "question": "What improvements can be made to this code? Consider performance, readability, and best practices.",
                "language": language
            }
        )
        
        if response.status_code == 200:
            return response.json()["analysis"]
        return None
    
    def explain_code(self, code: str, language: str = "python") -> str:
        """Explain what code does"""
        
        response = requests.post(
            f"{self.api_url}/analyze",
            json={
                "code": code,
                "question": "Explain what this code does step-by-step",
                "language": language
            }
        )
        
        if response.status_code == 200:
            return response.json()["analysis"]
        return None


# ============================================================================
# USE CASE 3: Document Summarizer
# ============================================================================

class DocumentSummarizer:
    """Summarize documents of various lengths"""
    
    def __init__(self, api_url: str = API_URL):
        self.api_url = api_url
    
    def summarize_concise(self, text: str) -> str:
        """Create a concise summary"""
        
        response = requests.post(
            f"{self.api_url}/summarize",
            json={
                "text": text,
                "max_length": 100,
                "style": "concise"
            }
        )
        
        if response.status_code == 200:
            return response.json()["summary"]
        return None
    
    def summarize_detailed(self, text: str) -> str:
        """Create a detailed summary"""
        
        response = requests.post(
            f"{self.api_url}/summarize",
            json={
                "text": text,
                "max_length": 300,
                "style": "detailed"
            }
        )
        
        if response.status_code == 200:
            return response.json()["summary"]
        return None


# ============================================================================
# USE CASE 4: Learning Assistant
# ============================================================================

class LearningAssistant:
    """Help explain complex topics"""
    
    def __init__(self, api_url: str = API_URL):
        self.api_url = api_url
    
    def explain_concept(self, concept: str, level: str = "beginner") -> str:
        """Explain a concept at different difficulty levels"""
        
        prompt = f"""Explain the concept of '{concept}' at a {level} level. 
Use simple language and provide examples if helpful."""
        
        response = requests.post(
            f"{self.api_url}/generate",
            json={
                "prompt": prompt,
                "max_tokens": 200,
                "temperature": 0.5
            }
        )
        
        if response.status_code == 200:
            return response.json()["generated_text"]
        return None
    
    def get_study_tips(self, topic: str) -> str:
        """Get study tips for a topic"""
        
        prompt = f"""Give 5 practical study tips for learning about '{topic}'. 
Be concise and actionable."""
        
        response = requests.post(
            f"{self.api_url}/generate",
            json={
                "prompt": prompt,
                "max_tokens": 150,
                "temperature": 0.6
            }
        )
        
        if response.status_code == 200:
            return response.json()["generated_text"]
        return None


# ============================================================================
# USE CASE 5: Q&A System
# ============================================================================

class QuestionAnswerer:
    """Answer questions from users"""
    
    def __init__(self, api_url: str = API_URL):
        self.api_url = api_url
    
    def answer_question(self, question: str, context: str = "") -> str:
        """Answer a question with optional context"""
        
        if context:
            prompt = f"Context: {context}\n\nQuestion: {question}\n\nAnswer:"
        else:
            prompt = f"Question: {question}\n\nAnswer:"
        
        response = requests.post(
            f"{self.api_url}/generate",
            json={
                "prompt": prompt,
                "max_tokens": 200,
                "temperature": 0.3  # Lower temperature for factual answers
            }
        )
        
        if response.status_code == 200:
            return response.json()["generated_text"]
        return None


# ============================================================================
# EXAMPLE USAGE
# ============================================================================

def main():
    """Demonstrate real-world usage"""
    
    print("\n" + "="*70)
    print("  REAL-WORLD EXAMPLES: Practical Uses of Local LLM")
    print("="*70 + "\n")
    
    # Example 1: Content Generator
    print("1️⃣  CONTENT GENERATOR")
    print("-" * 70)
    
    gen = ContentGenerator()
    
    intro = gen.generate_blog_intro("Artificial Intelligence", "professional")
    if intro:
        print(f"Blog Introduction:\n{intro}\n")
    
    outline = gen.generate_blog_outline("Machine Learning")
    if outline:
        print(f"Blog Outline:\n{outline}\n")
    
    # Example 2: Code Helper
    print("\n2️⃣  CODE HELPER")
    print("-" * 70)
    
    helper = CodeHelper()
    
    sample_code = """
def find_max(numbers):
    max_val = numbers[0]
    for num in numbers:
        if num > max_val:
            max_val = num
    return max_val
"""
    
    improvements = helper.suggest_improvements(sample_code)
    if improvements:
        print(f"Code Improvements:\n{improvements}\n")
    
    # Example 3: Document Summarizer
    print("\n3️⃣  DOCUMENT SUMMARIZER")
    print("-" * 70)
    
    summarizer = DocumentSummarizer()
    
    long_document = """
    Quantum computing represents a fundamental shift in computational paradigms. 
    Unlike classical computers that use bits (0 or 1), quantum computers use quantum bits or qubits, 
    which can exist in superposition states. This allows quantum computers to process multiple 
    possibilities simultaneously. Additionally, quantum entanglement enables correlations between 
    qubits that have no classical equivalent. These properties make quantum computers exceptionally 
    powerful for specific problem classes, such as cryptography, optimization, and molecular simulation. 
    However, quantum computers are not universally faster than classical computers. They excel at 
    certain tasks but would be overkill for everyday computing needs.
    """
    
    summary = summarizer.summarize_concise(long_document)
    if summary:
        print(f"Concise Summary:\n{summary}\n")
    
    # Example 4: Learning Assistant
    print("\n4️⃣  LEARNING ASSISTANT")
    print("-" * 70)
    
    assistant = LearningAssistant()
    
    concept = assistant.explain_concept("Neural Networks", "beginner")
    if concept:
        print(f"Concept Explanation:\n{concept}\n")
    
    tips = assistant.get_study_tips("Python Programming")
    if tips:
        print(f"Study Tips:\n{tips}\n")
    
    # Example 5: Q&A System
    print("\n5️⃣  QUESTION ANSWERER")
    print("-" * 70)
    
    qa = QuestionAnswerer()
    
    context = "Python is a high-level programming language known for its simplicity and readability."
    answer = qa.answer_question("What are the main advantages of Python?", context)
    if answer:
        print(f"Q: What are the main advantages of Python?\nA: {answer}\n")
    
    print("\n" + "="*70)
    print("✓ Examples completed!")
    print("="*70)
    print("""
📝 NEXT STEPS:

1. Adapt these examples for your use case
2. Combine multiple functions for complex workflows
3. Add error handling for production use
4. Experiment with different temperature/max_tokens values
5. Test with the interactive API docs: http://localhost:8000/docs

💡 Tips:
- Temperature 0.3-0.5: For factual/technical content
- Temperature 0.7-0.9: For creative content
- Always have error handling in production
- Consider implementing caching for repeated queries
    """)


if __name__ == "__main__":
    try:
        main()
    except requests.exceptions.ConnectionError:
        print("\n❌ Error: Cannot connect to the API server")
        print("Make sure to start the server first:")
        print("  python main.py")
    except Exception as e:
        print(f"\n❌ Error: {e}")
