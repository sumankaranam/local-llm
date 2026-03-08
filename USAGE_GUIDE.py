"""
Complete Guide: How to Use the Local LLM Inference API
Examples for different use cases and programming scenarios
"""

# ============================================================================
# EXAMPLE 1: Simple Python Requests (Easiest)
# ============================================================================

"""
Simple Text Generation with Requests Library
"""
import requests
import json

def example_simple_generation():
    """Generate text using simple HTTP request"""
    
    url = "http://localhost:8000/generate"
    
    payload = {
        "prompt": "What is artificial intelligence?",
        "max_tokens": 100,
        "temperature": 0.7,
        "top_p": 0.95,
        "top_k": 40
    }
    
    response = requests.post(url, json=payload)
    
    if response.status_code == 200:
        result = response.json()
        print("Generated Text:")
        print(result["generated_text"])
        print(f"Time: {result['inference_time_ms']}ms")
    else:
        print(f"Error: {response.status_code}")


# ============================================================================
# EXAMPLE 2: Streaming Response (Real-time Output)
# ============================================================================

"""
Stream text generation - get results in real-time
"""
def example_streaming_generation():
    """Stream generated text chunk by chunk"""
    
    url = "http://localhost:8000/generate-stream"
    
    payload = {
        "prompt": "Explain machine learning algorithms:",
        "max_tokens": 150,
        "temperature": 0.7
    }
    
    response = requests.post(url, json=payload, stream=True)
    
    print("Streaming Response:")
    for line in response.iter_lines():
        if line:
            # Parse Server-Sent Events format
            if line.startswith(b'data: '):
                data = json.loads(line[6:])
                print(data.get("response", ""), end="", flush=True)
    print("\n")


# ============================================================================
# EXAMPLE 3: Code Analysis
# ============================================================================

"""
Analyze code using the LLM
"""
def example_code_analysis():
    """Ask the model to analyze Python code"""
    
    url = "http://localhost:8000/analyze"
    
    payload = {
        "code": """def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)""",
        "question": "Explain what this function does and its time complexity",
        "language": "python"
    }
    
    response = requests.post(url, json=payload)
    
    if response.status_code == 200:
        result = response.json()
        print("Code Analysis:")
        print(result["analysis"])
    else:
        print(f"Error: {response.status_code}")


# ============================================================================
# EXAMPLE 4: Text Summarization
# ============================================================================

"""
Summarize long text
"""
def example_summarization():
    """Summarize a document"""
    
    url = "http://localhost:8000/summarize"
    
    long_text = """
    Machine learning is a subset of artificial intelligence (AI) that provides 
    systems the ability to automatically learn and improve from experience without 
    being explicitly programmed. Machine learning focuses on the development of 
    computer programs that can access data and use it to learn for themselves. 
    The process of learning begins with observations or data, such as examples, 
    direct experience, or instruction, to look for patterns in data and make 
    better decisions in the future based on the examples that we provide.
    """
    
    payload = {
        "text": long_text,
        "max_length": 50,
        "style": "concise"
    }
    
    response = requests.post(url, json=payload)
    
    if response.status_code == 200:
        result = response.json()
        print("Original length:", result["original_length"])
        print("Summary length:", result["summary_length"])
        print("Compression ratio:", result["compression_ratio"])
        print("\nSummary:")
        print(result["summary"])
    else:
        print(f"Error: {response.status_code}")


# ============================================================================
# EXAMPLE 5: Async/Await (For Async Applications)
# ============================================================================

"""
Using async requests for concurrent operations
"""
import asyncio
import httpx

async def example_async_generation():
    """Generate text using async/await"""
    
    async with httpx.AsyncClient() as client:
        response = await client.post(
            "http://localhost:8000/generate",
            json={
                "prompt": "What are the benefits of GPU computing?",
                "max_tokens": 100,
                "temperature": 0.7
            }
        )
        
        if response.status_code == 200:
            result = response.json()
            print("Generated:")
            print(result["generated_text"])
        else:
            print(f"Error: {response.status_code}")


async def example_concurrent_requests():
    """Run multiple inference requests concurrently"""
    
    prompts = [
        "What is Python used for?",
        "Explain neural networks",
        "What is cloud computing?"
    ]
    
    async with httpx.AsyncClient() as client:
        tasks = [
            client.post(
                "http://localhost:8000/generate",
                json={
                    "prompt": prompt,
                    "max_tokens": 50,
                    "temperature": 0.7
                }
            )
            for prompt in prompts
        ]
        
        responses = await asyncio.gather(*tasks)
        
        for i, response in enumerate(responses):
            if response.status_code == 200:
                result = response.json()
                print(f"\n{prompts[i]}")
                print(result["generated_text"][:100])


# ============================================================================
# EXAMPLE 6: Using with FastAPI/Web Framework
# ============================================================================

"""
Integrate the inference API into your FastAPI app
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import httpx

app = FastAPI()

class AnalysisRequest(BaseModel):
    text: str

@app.post("/my-analysis")
async def analyze_my_data(request: AnalysisRequest):
    """Your custom endpoint that uses the LLM"""
    
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                "http://localhost:8000/generate",
                json={
                    "prompt": f"Analyze this text and provide insights:\n{request.text}",
                    "max_tokens": 200,
                    "temperature": 0.5
                }
            )
            
            if response.status_code == 200:
                result = response.json()
                return {
                    "analysis": result["generated_text"],
                    "tokens": result["tokens_generated"]
                }
            else:
                raise HTTPException(status_code=500, detail="Inference failed")
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================================
# EXAMPLE 7: Batch Processing
# ============================================================================

"""
Process multiple items in batch
"""
def example_batch_processing():
    """Process multiple prompts sequentially"""
    
    prompts = [
        "Explain recursion",
        "What is an API?",
        "Describe cloud computing",
        "What is a database?"
    ]
    
    results = []
    
    for prompt in prompts:
        response = requests.post(
            "http://localhost:8000/generate",
            json={
                "prompt": prompt,
                "max_tokens": 75,
                "temperature": 0.7
            }
        )
        
        if response.status_code == 200:
            result = response.json()
            results.append({
                "prompt": prompt,
                "response": result["generated_text"],
                "time_ms": result["inference_time_ms"]
            })
    
    return results


# ============================================================================
# EXAMPLE 8: Error Handling & Retry Logic
# ============================================================================

"""
Robust error handling and retries
"""
import time
from requests.adapters import HTTPAdapter
from requests.packages.urllib3.util.retry import Retry

def create_session_with_retry():
    """Create a requests session with automatic retry logic"""
    
    session = requests.Session()
    
    retry_strategy = Retry(
        total=3,
        backoff_factor=1,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["POST", "GET"]
    )
    
    adapter = HTTPAdapter(max_retries=retry_strategy)
    session.mount("http://", adapter)
    session.mount("https://", adapter)
    
    return session

def example_robust_request():
    """Make a request with error handling"""
    
    session = create_session_with_retry()
    
    try:
        response = session.post(
            "http://localhost:8000/generate",
            json={
                "prompt": "What is machine learning?",
                "max_tokens": 100,
                "temperature": 0.7
            },
            timeout=30
        )
        
        response.raise_for_status()
        
        result = response.json()
        print("Success:")
        print(result["generated_text"])
        
    except requests.exceptions.Timeout:
        print("Request timed out")
    except requests.exceptions.ConnectionError:
        print("Connection error - is the server running?")
    except requests.exceptions.HTTPError as e:
        print(f"HTTP error: {e.response.status_code}")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        session.close()


# ============================================================================
# EXAMPLE 9: Custom Prompt Templates
# ============================================================================

"""
Create reusable prompt templates
"""
class PromptTemplate:
    """Template for creating consistent prompts"""
    
    SUMMARIZE = "Summarize this in 3 sentences: {text}"
    TRANSLATE = "Translate to English: {text}"
    CODE_REVIEW = "Review this code and suggest improvements:\n{code}"
    EXPLAIN = "Explain {topic} in simple terms"
    QUESTION_ANSWER = "Question: {question}\n\nAnswer:"
    
    @staticmethod
    def generate(template, **kwargs):
        """Generate prompt from template"""
        return template.format(**kwargs)

def example_templates():
    """Use prompt templates"""
    
    templates = [
        (PromptTemplate.SUMMARIZE, {"text": "Long text here..."}),
        (PromptTemplate.EXPLAIN, {"topic": "quantum computing"}),
        (PromptTemplate.QUESTION_ANSWER, {"question": "What is Python?"})
    ]
    
    for template, params in templates:
        prompt = PromptTemplate.generate(template, **params)
        
        response = requests.post(
            "http://localhost:8000/generate",
            json={
                "prompt": prompt,
                "max_tokens": 100,
                "temperature": 0.7
            }
        )
        
        if response.status_code == 200:
            print(response.json()["generated_text"])


# ============================================================================
# EXAMPLE 10: Check API Status
# ============================================================================

"""
Health checks and model information
"""
def example_health_check():
    """Check if the API is running"""
    
    try:
        response = requests.get("http://localhost:8000/health")
        
        if response.status_code == 200:
            health = response.json()
            print("✓ API Status: HEALTHY")
            print(f"  Model: {health['model']}")
            print(f"  GPU Available: {health['gpu_available']}")
            print(f"  Context Length: {health['context_length']} tokens")
        else:
            print("✗ API returned error status")
    
    except requests.exceptions.ConnectionError:
        print("✗ Cannot connect to API - is the server running?")
        print("  Run: python main.py")


def example_list_models():
    """List available models"""
    
    response = requests.get("http://localhost:8000/models")
    
    if response.status_code == 200:
        data = response.json()
        print(f"Available models: {data['models']}")
        print(f"Current model: {data['current_model']}")


# ============================================================================
# QUICK START GUIDE
# ============================================================================

if __name__ == "__main__":
    print("""
╔════════════════════════════════════════════════════════════════╗
║        LOCAL LLM INFERENCE API - USAGE GUIDE                  ║
╚════════════════════════════════════════════════════════════════╝

🚀 QUICK START:

1. Start the server:
   python main.py

2. API will be available at:
   - REST API: http://localhost:8000
   - Interactive Docs: http://localhost:8000/docs
   - OpenAPI Schema: http://localhost:8000/openapi.json

3. Basic example:
   import requests
   
   response = requests.post(
       "http://localhost:8000/generate",
       json={
           "prompt": "What is AI?",
           "max_tokens": 100,
           "temperature": 0.7
       }
   )
   print(response.json()["generated_text"])

📚 AVAILABLE ENDPOINTS:

1. POST /generate
   - Simple text generation
   - Returns: Full response immediately

2. POST /generate-stream
   - Streaming text generation
   - Returns: Real-time chunks

3. POST /analyze
   - Code/text analysis
   - Params: code, question, language

4. POST /summarize
   - Text summarization
   - Params: text, max_length, style

5. GET /health
   - Check API status

6. GET /models
   - List available models

7. GET /model-info
   - Get model details

⚡ PERFORMANCE TIPS:

- Use streaming for long responses
- Batch requests for multiple items
- Use lower temperature (0.3-0.5) for technical tasks
- Use higher temperature (0.8-1.0) for creative tasks
- Max tokens: Keep under 500 for faster responses

💻 YOUR GPU:
- RTX 4050 (6GB VRAM)
- Speed: ~26 tokens/sec
- Model: Llama 3.1 (4.58 GB)

🔗 DOCUMENTATION:
- Full API docs: http://localhost:8000/docs (when server is running)
- Swagger UI: Interactive endpoint testing
    """)
