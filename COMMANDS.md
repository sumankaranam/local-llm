# Command Reference for Local LLM

## Installation & Setup

```powershell
# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\Activate.ps1

# Install Ollama dependencies
pip install -r requirements.txt

# Install LlamaCPP dependencies (with CUDA)
$env:CMAKE_ARGS="-DLLAMA_CUDA=on"
pip install -r requirements-llamacpp.txt --no-cache-dir
```

## Running the Service

### Option 1: Ollama (Recommended)

```powershell
# Terminal 1: Start Ollama server
ollama serve

# Terminal 2: Start FastAPI service
python main.py
```

### Option 2: LlamaCPP (Advanced)

```powershell
# Download model first
# Then start service
python main_llamacpp.py
```

## Ollama Commands

```powershell
# Pull a model
ollama pull phi
ollama pull mistral
ollama pull neural-chat

# List installed models
ollama list

# Remove a model
ollama rm phi

# Run model directly (without API)
ollama run mistral "Your prompt here"

# Show model details
ollama show mistral

# Copy model
ollama cp mistral my-mistral

# Push to registry
ollama push myregistry/mymodel
```

## API Testing

### Using curl / Invoke-WebRequest

```powershell
# Check health
Invoke-WebRequest http://localhost:8000/health

# List models
Invoke-WebRequest http://localhost:8000/models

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
```

### Using Python

```powershell
# Run test suite
python test_api.py

# Run examples
python example.py

# Use client library
python
>>> from client import LocalLLMClient
>>> client = LocalLLMClient()
>>> result = client.generate("def hello")
>>> print(result["generated_text"])
```

## GPU Monitoring

```powershell
# Watch GPU in real-time
nvidia-smi -l 1

# One-time GPU check
nvidia-smi

# Detailed GPU info
nvidia-smi --query-gpu=index,name,memory.total,memory.used,memory.free,driver_version,pstate,temperature.gpu,power.draw,power.limit --format=csv
```

## Environment Variables

```powershell
# Set temporarily for current session
$env:OLLAMA_MODEL="mistral"
$env:CONTEXT_LENGTH="4096"

# Or create .env file and it will be auto-loaded
# See .env.example for all options
```

## Model Management

### Download Models Manually

```powershell
# Create models directory
mkdir models

# Download from HuggingFace (example)
# https://huggingface.co/TheBloke/Mistral-7B-Instruct-v0.1-GGUF

# Then configure in config.py
LLAMACPP_MODEL_PATH = "./models/mistral-7b-instruct.Q4_0.gguf"
```

### Model Quantization Sizes

```
Q2_K:  ~3 GB for 7B model (lowest quality)
Q3_K:  ~4 GB for 7B model
Q4_0:  ~4-5 GB for 7B model (recommended)
Q5_K:  ~5-6 GB for 7B model
Q6_K:  ~6-7 GB for 7B model (highest quality)
```

## Debugging & Troubleshooting

```powershell
# Enable debug logging
$env:LOG_LEVEL="DEBUG"
python main.py

# Check Python version
python --version

# Check installed packages
pip list | grep -E "fastapi|ollama|llama"

# Verify CUDA is available
python -c "import torch; print(torch.cuda.is_available())"

# Check NVIDIA drivers
nvidia-smi --version

# Test Ollama connection
curl http://localhost:11434/api/tags
```

## Performance Tuning

```powershell
# For low VRAM (6GB):
# Set in config.py:
CONTEXT_LENGTH = 2048
N_BATCH = 256
GPU_LAYERS = 25

# For high VRAM (8GB+):
CONTEXT_LENGTH = 4096
N_BATCH = 512
GPU_LAYERS = -1  # all layers

# Monitor during inference
Get-Process | Where-Object { $_.Name -eq "Python" } | Format-Table

# Background process to monitor GPU
while($true) { 
    Clear-Host
    nvidia-smi --query-gpu=utilization.gpu,utilization.memory,memory.used --format=csv,noheader -l 1
}
```

## Docker Commands

```powershell
# Build image
docker build -t local-llm-ollama .

# Run container
docker run -p 8000:8000 -p 11434:11434 local-llm-ollama

# Run with GPU support
docker run --gpus all -p 8000:8000 -p 11434:11434 local-llm-ollama

# Check logs
docker logs <container-id>

# Stop container
docker stop <container-id>
```

## Useful Aliases (PowerShell)

Add to PowerShell profile (`$PROFILE`):

```powershell
# Open profile editor
notepad $PROFILE

# Add these aliases
function llm-start { 
    Write-Host "Starting LLM service..."
    python main.py 
}

function llm-test { 
    python test_api.py 
}

function llm-example { 
    python example.py 
}

function ollama-list { 
    ollama list 
}

function gpu-monitor { 
    while($true) { 
        Clear-Host
        nvidia-smi
        Start-Sleep -Seconds 1
    } 
}
```

Then reload profile:
```powershell
. $PROFILE
```

## Common Issues & Fixes

```powershell
# Issue: ModuleNotFoundError: No module named 'fastapi'
# Fix:
pip install -r requirements.txt

# Issue: CUDA out of memory
# Fix:
# Edit config.py and reduce CONTEXT_LENGTH or switch to smaller model
ollama pull phi

# Issue: Connection refused to Ollama
# Fix:
ollama serve  # in another terminal

# Issue: Port 8000 already in use
# Fix:
# Kill the process using port 8000 or change PORT in config.py
netstat -ano | findstr :8000

# Issue: Model downloading slowly
# Fix:
# Check internet speed and Ollama cache:
echo $env:OLLAMA_HOME  # Shows where models are cached
```

## API Examples - Quick Copy-Paste

### Generate Text
```powershell
$body = @{
    prompt = "Write a Python function to calculate prime numbers"
    max_tokens = 200
} | ConvertTo-Json

Invoke-WebRequest -Uri "http://localhost:8000/generate" `
  -Method POST -Headers @{"Content-Type"="application/json"} `
  -Body $body | ConvertFrom-Json
```

### Code Analysis
```powershell
$body = @{
    code = "def bubble_sort(arr):`n    for i in range(len(arr)):`n        for j in range(len(arr)-1):`n            if arr[j] > arr[j+1]:`n                arr[j], arr[j+1] = arr[j+1], arr[j]`n    return arr"
    question = "What algorithm is this and what's the time complexity?"
    language = "python"
} | ConvertTo-Json

Invoke-WebRequest -Uri "http://localhost:8000/analyze" `
  -Method POST -Headers @{"Content-Type"="application/json"} `
  -Body $body | ConvertFrom-Json
```

### Summarize Text
```powershell
$body = @{
    text = "Python is a high-level, interpreted programming language known for its simplicity. It was created by Guido van Rossum in 1991 and has become one of the most popular languages due to its readable syntax and extensive libraries."
    max_length = 50
    style = "concise"
} | ConvertTo-Json

Invoke-WebRequest -Uri "http://localhost:8000/summarize" `
  -Method POST -Headers @{"Content-Type"="application/json"} `
  -Body $body | ConvertFrom-Json
```

## Performance Benchmarks for RTX 4050

Expected inference times (approximate):

```
Model: Phi (3.8B)
- Context: 2048 tokens
- Output: 100 tokens
- Time: 2-4 seconds

Model: Mistral (7B quantized Q4_0)
- Context: 2048 tokens  
- Output: 100 tokens
- Time: 4-8 seconds

Model: DeepSeek Coder (1.3B)
- Context: 2048 tokens
- Output: 100 tokens
- Time: 1-2 seconds
```

---

**Tip**: Bookmark this file for quick reference!
