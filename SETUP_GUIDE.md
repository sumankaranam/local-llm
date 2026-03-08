# Setup Guide for Local LLM Inference Service

## Quick Start Guide (5 minutes)

### Step 1: Install Ollama (Easiest Method)

**Windows**:
1. Download: https://ollama.ai/download/windows
2. Run the installer
3. Open PowerShell and verify:
   ```powershell
   ollama --version
   ```

### Step 2: Pull a Model

```powershell
# For general tasks (recommended for 6GB VRAM)
ollama pull phi

# Or for code generation
ollama pull mistral

# Or for smaller devices
ollama pull neural-chat
```

Check available models:
```powershell
ollama list
```

### Step 3: Setup Python Project

```powershell
cd C:\Users\suman\local_llm

# Create virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

### Step 4: Run the Service

**Terminal 1 - Start Ollama**:
```powershell
ollama serve
```

**Terminal 2 - Start FastAPI Service**:
```powershell
cd C:\Users\suman\local_llm
.\venv\Scripts\Activate.ps1
python main.py
```

Service will be available at: http://localhost:8000

### Step 5: Test the Service

```powershell
# In a new terminal
.\venv\Scripts\Activate.ps1
python test_api.py
```

Or use the interactive API docs:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

---

## Advanced Setup (LlamaCPP)

Use this for maximum performance and control.

### Prerequisites

- CUDA Toolkit 11.8 or 12.x
- Download a GGUF model from: https://huggingface.co/TheBloke

### Installation

```powershell
cd C:\Users\suman\local_llm

# Create virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

# Install with CUDA support
# For CUDA 11:
$env:CMAKE_ARGS="-DLLAMA_CUDA=on"
pip install llama-cpp-python --no-cache-dir

# For CUDA 12:
$env:CMAKE_ARGS="-DLLAMA_CUDA=on"
pip install llama-cpp-python --no-cache-dir

# Install other dependencies
pip install -r requirements-llamacpp.txt
```

### Download a Model

1. Visit: https://huggingface.co/TheBloke
2. Download a GGUF model (recommended: Q4_0 or Q5_0 quantization)
3. Place in `models/` directory

Example models:
- `Mistral-7B-Instruct-v0.1-GGUF` (4-5GB)
- `Phi-2-GGUF` (2-3GB)
- `neural-chat-7b-v3-1-GGUF` (3-4GB)

### Configure

Edit `config.py`:
```python
LLAMACPP_MODEL_PATH = "./models/mistral-7b-instruct.Q4_0.gguf"
GPU_LAYERS = 30  # Adjust based on your VRAM
```

### Run

```powershell
python main_llamacpp.py
```

---

## Model Recommendations for 6GB VRAM RTX 4050

### Option 1: Phi-3 Mini (Recommended for beginners)
- **Size**: 3.8B parameters
- **VRAM**: 2-3GB
- **Speed**: Very fast
- **Best for**: General tasks, chat, coding
- **Get it**: `ollama pull phi`

### Option 2: Mistral-7B (Recommended for balance)
- **Size**: 7B parameters
- **VRAM**: 4-5GB (quantized Q4_0)
- **Speed**: Fast
- **Best for**: Coding, analysis, chat
- **Get it**: `ollama pull mistral`

### Option 3: Neural Chat (Optimized)
- **Size**: 7B parameters
- **VRAM**: 3-4GB
- **Speed**: Fast
- **Best for**: Conversational, coding
- **Get it**: `ollama pull neural-chat`

### Option 4: DeepSeek Coder (Code Specialist)
- **Size**: 1.3B parameters
- **VRAM**: 1-2GB
- **Speed**: Very fast
- **Best for**: Code generation, code review
- **Get it**: `ollama pull deepseek-coder`

---

## Performance Tuning

### Monitor GPU Usage
```powershell
# Real-time GPU monitoring
nvidia-smi -l 1

# Or install GPU-Z from NVIDIA website
```

### Optimize Context Length

Edit `config.py`:
```python
CONTEXT_LENGTH = 2048  # Reduce if VRAM is tight
```

### Optimize Batch Size (LlamaCPP)

```python
N_BATCH = 512  # Reduce for lower VRAM: 256 or 128
```

### GPU Layer Allocation (LlamaCPP)

```python
# For 6GB VRAM:
GPU_LAYERS = 30    # 7B model - mostly GPU
GPU_LAYERS = -1    # Use all available layers
```

---

## API Usage Examples

### Using curl

```powershell
# Generate text
$body = @{
    prompt = "def fibonacci"
    max_tokens = 100
    temperature = 0.7
} | ConvertTo-Json

Invoke-WebRequest -Uri "http://localhost:8000/generate" `
  -Method POST `
  -ContentType "application/json" `
  -Body $body

# Analyze code
$codeBody = @{
    code = "def add(a, b):\n    return a + b"
    question = "What does this do?"
    language = "python"
} | ConvertTo-Json

Invoke-WebRequest -Uri "http://localhost:8000/analyze" `
  -Method POST `
  -ContentType "application/json" `
  -Body $codeBody
```

### Using Python

```python
from client import LocalLLMClient

client = LocalLLMClient()

# Generate
result = client.generate(
    prompt="def fibonacci",
    max_tokens=100,
)
print(result["generated_text"])

# Analyze
analysis = client.analyze_code(
    code="def add(a, b):\n    return a + b",
    question="What does this function do?"
)
print(analysis["analysis"])

client.close()
```

---

## Troubleshooting

### Issue: "Connection refused" or "Ollama server not running"

**Solution**:
```powershell
# Make sure Ollama is running in another terminal
ollama serve

# Then start the FastAPI service
python main.py
```

### Issue: CUDA out of memory

**Solutions**:
1. Reduce context length in `config.py`
2. Use a smaller model: `ollama pull phi`
3. Use lower quantization: Q3_K instead of Q5_0

### Issue: Very slow inference

**Check**:
```powershell
nvidia-smi  # Check GPU utilization
```

If GPU utilization is low, try:
- Warm up the model with a test query
- Check if model is running on CPU instead of GPU
- Reduce batch size

### Issue: Model file not found (LlamaCPP)

**Solution**:
1. Create `models/` directory
2. Download GGUF file from HuggingFace
3. Update `LLAMACPP_MODEL_PATH` in `config.py`

---

## Resources

- **Ollama**: https://ollama.ai
- **Models**: https://huggingface.co/models (filter by GGUF)
- **LlamaCPP**: https://github.com/ggerganov/llama.cpp
- **FastAPI Docs**: https://fastapi.tiangolo.com/
- **TheBloke Quantized Models**: https://huggingface.co/TheBloke

---

## Next Steps

1. ✓ Install Ollama and pull a model
2. ✓ Setup Python environment
3. ✓ Run the service
4. ✓ Test with the API
5. → Build your application on top of the API!

---

## Example Application Ideas

- Code assistant in your IDE
- Local document summarizer
- Text analysis tool
- Code reviewer
- Documentation generator
- Learning companion chatbot
