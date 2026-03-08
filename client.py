"""
Python client library for Local LLM Inference Service
"""
import httpx
from typing import Optional, List, Generator
import json


class LocalLLMClient:
    """Client for interacting with Local LLM Inference Service"""
    
    def __init__(self, base_url: str = "http://localhost:8000"):
        """
        Initialize client
        
        Args:
            base_url: Base URL of the inference service
        """
        self.base_url = base_url
        self.client = httpx.Client(base_url=base_url)
    
    def health_check(self) -> dict:
        """Check service health"""
        response = self.client.get("/health")
        response.raise_for_status()
        return response.json()
    
    def get_models(self) -> dict:
        """Get list of available models"""
        response = self.client.get("/models")
        response.raise_for_status()
        return response.json()
    
    def get_model_info(self) -> dict:
        """Get current model information"""
        response = self.client.get("/model-info")
        response.raise_for_status()
        return response.json()
    
    def generate(
        self,
        prompt: str,
        max_tokens: int = 256,
        temperature: float = 0.7,
        top_p: float = 0.95,
        top_k: int = 40,
    ) -> dict:
        """
        Generate text
        
        Args:
            prompt: Input prompt
            max_tokens: Maximum tokens to generate
            temperature: Sampling temperature
            top_p: Nucleus sampling parameter
            top_k: Top-k sampling parameter
            
        Returns:
            Generation result
        """
        payload = {
            "prompt": prompt,
            "max_tokens": max_tokens,
            "temperature": temperature,
            "top_p": top_p,
            "top_k": top_k,
            "stream": False,
        }
        
        response = self.client.post("/generate", json=payload)
        response.raise_for_status()
        return response.json()
    
    def generate_stream(
        self,
        prompt: str,
        max_tokens: int = 256,
        temperature: float = 0.7,
    ) -> Generator[str, None, None]:
        """
        Generate text with streaming
        
        Args:
            prompt: Input prompt
            max_tokens: Maximum tokens to generate
            temperature: Sampling temperature
            
        Yields:
            Generated tokens
        """
        payload = {
            "prompt": prompt,
            "max_tokens": max_tokens,
            "temperature": temperature,
            "stream": True,
        }
        
        with self.client.stream("POST", "/generate-stream", json=payload) as response:
            response.raise_for_status()
            for line in response.iter_lines():
                if line.startswith("data: "):
                    data = json.loads(line[6:])
                    yield data.get("token", "")
    
    def analyze_code(
        self,
        code: str,
        question: str,
        language: str = "python",
    ) -> dict:
        """
        Analyze code
        
        Args:
            code: Code to analyze
            question: Question about the code
            language: Programming language
            
        Returns:
            Analysis result
        """
        payload = {
            "code": code,
            "question": question,
            "language": language,
        }
        
        response = self.client.post("/analyze", json=payload)
        response.raise_for_status()
        return response.json()
    
    def summarize(
        self,
        text: str,
        max_length: int = 150,
        style: str = "concise",
    ) -> dict:
        """
        Summarize text
        
        Args:
            text: Text to summarize
            max_length: Maximum summary length
            style: Summary style
            
        Returns:
            Summarization result
        """
        payload = {
            "text": text,
            "max_length": max_length,
            "style": style,
        }
        
        response = self.client.post("/summarize", json=payload)
        response.raise_for_status()
        return response.json()
    
    def close(self):
        """Close the client"""
        self.client.close()
    
    def __enter__(self):
        """Context manager entry"""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        self.close()


# Example usage
if __name__ == "__main__":
    # Initialize client
    client = LocalLLMClient()
    
    # Check health
    print("Health check:", client.health_check())
    
    # Generate text
    result = client.generate(
        prompt="def fibonacci",
        max_tokens=100,
        temperature=0.7,
    )
    print("\\nGenerated text:")
    print(result["generated_text"])
    
    # Analyze code
    code = """def add(a, b):
    return a + b"""
    
    analysis = client.analyze_code(
        code=code,
        question="What does this function do?",
    )
    print("\\nCode analysis:")
    print(analysis["analysis"])
    
    # Summarize text
    text = "Python is a high-level, interpreted programming language. It is known for its simplicity and readability."
    summary = client.summarize(text=text, max_length=50)
    print("\\nSummary:")
    print(summary["summary"])
    
    client.close()
