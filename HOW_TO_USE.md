# How to Use the Local LLM Inference API

## Quick Start

### 1. Start the API Server
```bash
python main.py
```

The server will start at: `http://localhost:8000`

### 2. Access the Interactive Documentation
Open in your browser: `http://localhost:8000/docs`

You can test all endpoints directly from this interface!

---

## 5-Minute Usage Guide

### Simple Text Generation (Python)

```python
import requests

response = requests.post(
    "http://localhost:8000/generate",
    json={
        "prompt": "What is artificial intelligence?",
        "max_tokens": 100,
        "temperature": 0.7
    }
)

result = response.json()
print(result["generated_text"])
```

### Using cURL

```bash
curl -X POST "http://localhost:8000/generate" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Explain quantum computing",
    "max_tokens": 100,
    "temperature": 0.7
  }'
```

### Using JavaScript/Node.js

```javascript
fetch('http://localhost:8000/generate', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
    },
    body: JSON.stringify({
        prompt: 'What is machine learning?',
        max_tokens: 100,
        temperature: 0.7
    })
})
.then(response => response.json())
.then(data => console.log(data.generated_text))
```

---

## Available Endpoints

### 1. **POST /generate** - Text Generation
Generate text from a prompt.

**Request:**
```json
{
  "prompt": "Your prompt here",
  "max_tokens": 100,
  "temperature": 0.7,
  "top_p": 0.95,
  "top_k": 40
}
```

**Response:**
```json
{
  "generated_text": "Generated response...",
  "tokens_generated": 42,
  "inference_time_ms": 1500
}
```

**Parameters:**
- `prompt` (string, required): The input prompt
- `max_tokens` (int): Max tokens to generate (default: 256)
- `temperature` (float): Randomness (0.0-2.0, default: 0.7)
- `top_p` (float): Nucleus sampling (default: 0.95)
- `top_k` (int): Top-k sampling (default: 40)

**Tips:**
- **Temperature 0.3-0.5**: For technical/factual content
- **Temperature 0.7-0.9**: For creative content
- **Low temperature**: More deterministic
- **High temperature**: More random/creative

---

### 2. **POST /generate-stream** - Streaming Text
Get real-time chunks of generated text.

**Request:** Same as `/generate`

**Response:** Server-Sent Events stream

**Python Example:**
```python
import requests

response = requests.post(
    "http://localhost:8000/generate-stream",
    json={
        "prompt": "Write a story about...",
        "max_tokens": 200,
        "temperature": 0.8
    },
    stream=True
)

for line in response.iter_lines():
    if line.startswith(b'data: '):
        data = json.loads(line[6:])
        print(data.get("response", ""), end="", flush=True)
```

---

### 3. **POST /analyze** - Code Analysis
Analyze code and get suggestions.

**Request:**
```json
{
  "code": "your code here",
  "question": "What does this do?",
  "language": "python"
}
```

**Response:**
```json
{
  "code": "...",
  "question": "...",
  "analysis": "Detailed analysis...",
  "language": "python",
  "inference_time_ms": 2000
}
```

**Example:**
```python
requests.post("http://localhost:8000/analyze", json={
    "code": "def fib(n):\n    return fib(n-1) + fib(n-2)",
    "question": "Is this efficient? Why or why not?",
    "language": "python"
})
```

---

### 4. **POST /summarize** - Text Summarization
Summarize long text.

**Request:**
```json
{
  "text": "Long text to summarize",
  "max_length": 150,
  "style": "concise"
}
```

**Response:**
```json
{
  "original_text": "...",
  "summary": "...",
  "original_length": 5000,
  "summary_length": 150,
  "compression_ratio": 0.03
}
```

**Styles:**
- `"concise"`: Brief, bullet-point style
- `"detailed"`: Paragraph form
- `"bullet"`: Numbered list

---

### 5. **GET /health** - Health Check
Check if the service is running.

**Response:**
```json
{
  "status": "healthy",
  "model": "llama3.1:latest",
  "gpu_available": true,
  "context_length": 2048
}
```

---

### 6. **GET /models** - List Available Models
Get all available models in Ollama.

**Response:**
```json
{
  "models": ["llama3.1:latest"],
  "current_model": "llama3.1:latest",
  "total_models": 1
}
```

---

### 7. **GET /model-info** - Model Information
Get details about the current model.

**Response:**
```json
{
  "name": "llama3.1:latest",
  "type": "Llama",
  "context_length": 2048,
  "quantization": "auto",
  "framework": "Ollama"
}
```

---

## Real-World Use Cases

### 1. Content Creation
```python
# Generate blog content
response = requests.post("http://localhost:8000/generate", json={
    "prompt": "Write an introduction about Python for beginners",
    "max_tokens": 200,
    "temperature": 0.7
})
```

### 2. Code Review
```python
# Get code suggestions
response = requests.post("http://localhost:8000/analyze", json={
    "code": your_code,
    "question": "Suggest improvements",
    "language": "python"
})
```

### 3. Document Summarization
```python
# Summarize a document
response = requests.post("http://localhost:8000/summarize", json={
    "text": long_article,
    "max_length": 200,
    "style": "concise"
})
```

### 4. Q&A System
```python
# Answer questions
response = requests.post("http://localhost:8000/generate", json={
    "prompt": "Q: What is AI?\nA:",
    "max_tokens": 100,
    "temperature": 0.3
})
```

---

## Performance Information

### Your System
- **GPU**: NVIDIA RTX 4050
- **VRAM**: 6 GB
- **Model**: Llama 3.1 (4.58 GB)
- **Speed**: ~26 tokens/second
- **Generation Time**: ~38ms per token

### Optimization Tips
1. **Batch requests** for multiple items
2. **Use streaming** for long responses
3. **Lower temperature** for faster/deterministic output
4. **Reduce max_tokens** for quicker responses
5. **Reuse connections** for multiple requests

---

## Error Handling

### Example with Error Handling
```python
import requests
import time

def make_request_with_retry(payload, max_retries=3):
    url = "http://localhost:8000/generate"
    
    for attempt in range(max_retries):
        try:
            response = requests.post(url, json=payload, timeout=30)
            
            if response.status_code == 200:
                return response.json()
            elif response.status_code == 503:
                print("Service unavailable, retrying...")
                time.sleep(2 ** attempt)  # Exponential backoff
            else:
                print(f"Error: {response.status_code}")
                return None
        
        except requests.exceptions.Timeout:
            print("Request timed out")
        except requests.exceptions.ConnectionError:
            print("Connection error - server not running?")
            return None
    
    return None
```

---

## Integration Examples

### FastAPI Application
```python
from fastapi import FastAPI
import httpx

app = FastAPI()

@app.post("/my-endpoint")
async def my_endpoint(text: str):
    async with httpx.AsyncClient() as client:
        response = await client.post(
            "http://localhost:8000/generate",
            json={"prompt": text, "max_tokens": 100}
        )
        return response.json()
```

### Flask Application
```python
from flask import Flask, request
import requests

app = Flask(__name__)

@app.route("/generate", methods=["POST"])
def generate():
    data = request.json
    response = requests.post(
        "http://localhost:8000/generate",
        json=data
    )
    return response.json()
```

---

## Troubleshooting

### "Cannot connect to server"
```bash
# Make sure the server is running:
python main.py

# Check if Ollama is running:
ollama serve
```

### Slow responses
1. Check GPU usage: `nvidia-smi`
2. Reduce `max_tokens`
3. Lower `temperature`
4. Check system resources

### High memory usage
1. Reduce `max_tokens`
2. Use streaming for long responses
3. Close other applications

---

## Example Files in This Repository

1. **`example_usage.py`** - Interactive examples you can run
2. **`real_world_examples.py`** - Practical use cases
3. **`USAGE_GUIDE.py`** - Complete reference guide

## Run the Examples

```bash
# Basic examples
python example_usage.py

# Real-world use cases
python real_world_examples.py

# Check GPU usage during inference
python test_gpu_inference.py
```

---

## API Documentation

### Interactive Swagger UI
When the server is running, visit: `http://localhost:8000/docs`

Here you can:
- Test all endpoints
- See request/response schemas
- Try different parameters
- View error responses

### OpenAPI Schema
Download the OpenAPI specification: `http://localhost:8000/openapi.json`

---

## Parameters Reference

### Temperature
- **0.0**: Deterministic (same output every time)
- **0.3-0.5**: Good for technical/factual content
- **0.7**: Balanced (default)
- **0.9-1.0**: Creative/diverse output
- **1.5+**: Very random/experimental

### Top-P (Nucleus Sampling)
- Controls diversity via cumulative probability
- **0.9**: More diverse
- **0.95**: Balanced (default)
- **0.99**: Very diverse

### Top-K
- Limits to top K most likely tokens
- **40**: Default (good for most cases)
- **10**: More focused
- **100**: More diverse

### Max Tokens
- **50-100**: Short responses (faster)
- **200-500**: Medium responses
- **500+**: Long responses (slower)

---

## Support & Further Help

If you encounter issues:

1. Check the server logs: `python main.py` (watch the console)
2. Verify Ollama is running: `ollama serve`
3. Test the API: `curl http://localhost:8000/health`
4. Check the interactive docs: `http://localhost:8000/docs`

---

**Happy inferencing! 🚀**
