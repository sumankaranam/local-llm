"""
Test script for Local LLM Inference Service API
"""
import asyncio
import httpx
import json
from typing import Optional


class APITester:
    """Test suite for LLM inference API"""
    
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url
        self.client = None
    
    async def setup(self):
        """Setup async client"""
        self.client = httpx.AsyncClient(base_url=self.base_url)
    
    async def teardown(self):
        """Close async client"""
        if self.client:
            await self.client.aclose()
    
    async def test_health(self):
        """Test health endpoint"""
        print("\\n=== Testing Health Endpoint ===")
        try:
            response = await self.client.get("/health")
            print(f"Status: {response.status_code}")
            print(f"Response: {json.dumps(response.json(), indent=2)}")
            assert response.status_code == 200
            print("✓ Health check passed")
        except Exception as e:
            print(f"✗ Health check failed: {e}")
    
    async def test_models(self):
        """Test models endpoint"""
        print("\\n=== Testing Models Endpoint ===")
        try:
            response = await self.client.get("/models")
            if response.status_code == 200:
                print(f"Available models: {json.dumps(response.json(), indent=2)}")
                print("✓ Models endpoint passed")
            else:
                print(f"Status: {response.status_code}")
        except Exception as e:
            print(f"✗ Models test failed: {e}")
    
    async def test_generate(self):
        """Test text generation"""
        print("\\n=== Testing Text Generation ===")
        try:
            payload = {
                "prompt": "What is Python?",
                "max_tokens": 100,
                "temperature": 0.7,
            }
            response = await self.client.post("/generate", json=payload)
            print(f"Status: {response.status_code}")
            
            if response.status_code == 200:
                result = response.json()
                print(f"Prompt: {result['prompt']}")
                print(f"Generated: {result['generated_text'][:200]}...")
                print(f"Tokens: {result['tokens_generated']}")
                print(f"Time: {result['inference_time_ms']:.2f}ms")
                print("✓ Generation test passed")
            else:
                print(f"Error: {response.text}")
        except Exception as e:
            print(f"✗ Generation test failed: {e}")
    
    async def test_code_analysis(self):
        """Test code analysis"""
        print("\\n=== Testing Code Analysis ===")
        try:
            payload = {
                "code": "def greet(name):\\n    return f'Hello, {name}!'",
                "question": "What does this function do?",
                "language": "python",
            }
            response = await self.client.post("/analyze", json=payload)
            print(f"Status: {response.status_code}")
            
            if response.status_code == 200:
                result = response.json()
                print(f"Language: {result['language']}")
                print(f"Question: {result['question']}")
                print(f"Analysis: {result['analysis'][:200]}...")
                print("✓ Code analysis test passed")
            else:
                print(f"Error: {response.text}")
        except Exception as e:
            print(f"✗ Code analysis test failed: {e}")
    
    async def test_summarization(self):
        """Test text summarization"""
        print("\\n=== Testing Text Summarization ===")
        try:
            text = """
            Python is a high-level, interpreted programming language known for its simplicity 
            and readability. Created by Guido van Rossum in 1991, Python has become one of the 
            most popular programming languages in the world. It supports multiple programming 
            paradigms including procedural, object-oriented, and functional programming. Python 
            has a large standard library and is widely used in web development, data science, 
            artificial intelligence, and scientific computing.
            """
            
            payload = {
                "text": text,
                "max_length": 100,
                "style": "concise",
            }
            response = await self.client.post("/summarize", json=payload)
            print(f"Status: {response.status_code}")
            
            if response.status_code == 200:
                result = response.json()
                print(f"Original length: {result['original_length']} chars")
                print(f"Summary length: {result['summary_length']} chars")
                print(f"Compression: {result['compression_ratio']:.2%}")
                print(f"Summary: {result['summary']}")
                print("✓ Summarization test passed")
            else:
                print(f"Error: {response.text}")
        except Exception as e:
            print(f"✗ Summarization test failed: {e}")
    
    async def run_all_tests(self):
        """Run all tests"""
        print("Starting API Tests...")
        print(f"Target: {self.base_url}")
        
        try:
            await self.setup()
            
            await self.test_health()
            await self.test_models()
            await self.test_generate()
            await self.test_code_analysis()
            await self.test_summarization()
            
            print("\\n=== All Tests Complete ===")
        
        except Exception as e:
            print(f"\\nTest suite error: {e}")
        
        finally:
            await self.teardown()


async def main():
    """Main test runner"""
    tester = APITester(base_url="http://localhost:8000")
    await tester.run_all_tests()


if __name__ == "__main__":
    print("Local LLM Inference Service - API Test Suite")
    print("=" * 50)
    print("Make sure the service is running: python main.py")
    print()
    
    asyncio.run(main())
