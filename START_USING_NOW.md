# 🚀 How to Use Your Local LLM Inference System

## ⚡ QUICK START (30 seconds)

### Step 1: Start the Server
Open a terminal and run:
```bash
python main.py
```

### Step 2: Make Your First Request
In another terminal, run Python:
```python
import requests

response = requests.post(
    "http://localhost:8000/generate",
    json={
        "prompt": "What is machine learning?",
        "max_tokens": 100,
        "temperature": 0.7
    }
)

print(response.json()["generated_text"])
```

### Step 3: Get Results!
Your Llama 3.1 model will generate a response using your GPU.

---

## 📚 Available Documentation

You now have several files to learn from:

### 1. **`HOW_TO_USE.md`** ⭐ START HERE
- Complete reference guide
- All endpoint documentation
- Real-world examples
- Troubleshooting
- Parameter explanations

### 2. **`example_usage.py`** - Interactive Examples
Run this to see working examples:
```bash
python example_usage.py
```

Demonstrates:
- Simple text generation
- Code analysis
- Text summarization
- Batch processing
- API health checks

### 3. **`real_world_examples.py`** - Practical Use Cases
Real-world applications with complete classes:
```bash
python real_world_examples.py
```

Includes:
- Content generator for blogging
- Code helper/reviewer
- Document summarizer
- Learning assistant
- Q&A system

### 4. **`USAGE_GUIDE.py`** - Comprehensive Reference
10 different usage patterns:
- Simple requests
- Streaming
- Async/await
- FastAPI integration
- Error handling
- Batch processing
- Retry logic
- Prompt templates

---

## 🎯 Most Common Use Cases

### 1. **Simple Text Generation**
```python
import requests

response = requests.post("http://localhost:8000/generate", json={
    "prompt": "Write a Python function to calculate factorial",
    "max_tokens": 100,
    "temperature": 0.7
})

print(response.json()["generated_text"])
```

### 2. **Code Analysis**
```python
requests.post("http://localhost:8000/analyze", json={
    "code": "def fib(n): return fib(n-1) + fib(n-2)",
    "question": "Is this efficient? Why?",
    "language": "python"
})
```

### 3. **Summarize Documents**
```python
requests.post("http://localhost:8000/summarize", json={
    "text": "Your long text here...",
    "max_length": 150,
    "style": "concise"
})
```

### 4. **Streaming Responses** (Real-time)
```python
import requests
import json

response = requests.post(
    "http://localhost:8000/generate-stream",
    json={"prompt": "Story about...", "max_tokens": 200},
    stream=True
)

for line in response.iter_lines():
    if line.startswith(b'data: '):
        data = json.loads(line[6:])
        print(data.get("response", ""), end="", flush=True)
```

---

## 🌐 API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/generate` | POST | Generate text |
| `/generate-stream` | POST | Stream text generation |
| `/analyze` | POST | Analyze code |
| `/summarize` | POST | Summarize text |
| `/health` | GET | Check status |
| `/models` | GET | List models |
| `/model-info` | GET | Model details |
| `/docs` | GET | Interactive API docs |

---

## 🔧 Key Parameters

### Temperature (Creativity)
- **0.3-0.5**: Technical/factual content (deterministic)
- **0.7**: Balanced (default)
- **0.9+**: Creative content (random)

### Max Tokens (Length)
- **50**: Short responses
- **100-200**: Medium responses
- **500**: Long responses
- **1000+**: Very long (slower)

### Top-P & Top-K (Sampling)
- Default values work well for most cases
- Adjust for more/less diversity if needed

---

## 📊 Your System Performance

```
GPU: NVIDIA RTX 4050
VRAM: 6 GB
Model: Llama 3.1 (4.58 GB)
Speed: ~26 tokens/second
Inference Time: ~38ms per token
GPU Status: ✓ ACTIVE
```

---

## 🎓 Learning Path

1. **Start**: Read `HOW_TO_USE.md`
2. **Try**: Run `example_usage.py`
3. **Explore**: Look at `real_world_examples.py`
4. **Reference**: Use `USAGE_GUIDE.py` for patterns
5. **Test**: Use the interactive API docs at `http://localhost:8000/docs`

---

## ✅ Verification Commands

Check if everything is working:

```python
import requests

# Test 1: Health check
response = requests.get("http://localhost:8000/health")
print(response.json())

# Test 2: Simple generation
response = requests.post("http://localhost:8000/generate", 
    json={"prompt": "Hello", "max_tokens": 10})
print(response.json()["generated_text"])

# Test 3: GPU check
# Run: python test_gpu_inference.py
```

---

## 🚀 Next Steps

1. **Decide your use case** (content, code help, summarization, etc.)
2. **Choose the endpoint** (generate, analyze, summarize)
3. **Write your code** (use examples as reference)
4. **Test with `/docs`** (interactive API testing)
5. **Integrate into your app** (FastAPI, Flask, etc.)

---

## 💡 Pro Tips

1. **Use streaming** for long responses (real-time feedback)
2. **Lower temperature** for factual content (0.3-0.5)
3. **Higher temperature** for creative content (0.8-1.0)
4. **Batch requests** for multiple items
5. **Use context** in prompts for better results
6. **Cache responses** to save time
7. **Monitor GPU** with `nvidia-smi` in another terminal

---

## 📞 Need Help?

1. **Check the logs**: Watch `python main.py` output
2. **Test the API**: Visit `http://localhost:8000/docs`
3. **Run tests**: Execute `example_usage.py`
4. **Monitor GPU**: Run `python test_gpu_inference.py`
5. **Verify connection**: `python test_ollama_llama31.py`

---

## 🎯 Summary

Your Local LLM system is fully set up and ready to use!

✅ GPU is detected and working  
✅ Llama 3.1 model is loaded  
✅ API server is ready  
✅ Multiple endpoints available  
✅ GPU acceleration active  

**You're good to go! Start with `HOW_TO_USE.md` 🚀**
