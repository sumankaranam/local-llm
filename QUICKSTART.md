# Getting Started with Local LLM on Your RTX 4050

## Your Hardware
- **GPU**: NVIDIA RTX 4050 (6GB VRAM)
- **Use Cases**: Coding assistance, text analysis, local inference

## 📋 What You Got

This project provides a **professional-grade inference service** that allows you to:
- ✅ Run open-source LLMs locally on your GPU
- ✅ Expose models as a REST API
- ✅ Use for code generation and analysis
- ✅ Perform text summarization
- ✅ Zero data privacy concerns (everything runs locally)

## 🚀 Quick Start (10 minutes)

### Step 1: Install Ollama
1. Download from: https://ollama.ai/download/windows
2. Run the installer
3. Verify in PowerShell:
   ```powershell
   ollama --version
   ```

### Step 2: Download a Model
```powershell
# Recommended for 6GB VRAM
ollama pull phi

# Or for coding tasks
ollama pull mistral

# Check what you have
ollama list
```

### Step 3: Setup Python Project
```powershell
cd C:\Users\suman\local_llm

# Create & activate virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

### Step 4: Run the Service

**Terminal 1** - Start Ollama:
```powershell
ollama serve
```

**Terminal 2** - Start API Service:
```powershell
cd C:\Users\suman\local_llm
.\venv\Scripts\Activate.ps1
python main.py
```

### Step 5: Test It
Open http://localhost:8000/docs in your browser and try the API!

Or run the example:
```powershell
python example.py
```

## 📊 Model Comparison for Your RTX 4050

| Model | Size | VRAM | Speed | Best For |
|-------|------|------|-------|----------|
| **Phi** | 3.8B | 2-3GB | ⚡⚡⚡ | General, fastest |
| **DeepSeek Coder** | 1.3B | 1-2GB | ⚡⚡⚡⚡ | Code generation |
| **Mistral** | 7B | 4-5GB | ⚡⚡ | Coding, analysis |
| **Neural Chat** | 7B | 3-4GB | ⚡⚡ | Conversation |

**Recommendation**: Start with **Phi** - it's fast, accurate, and uses minimal VRAM.

## 🏗 Project Structure

```
local_llm/
├── main.py                 # FastAPI service (uses Ollama)
├── main_llamacpp.py        # Alternative (direct GGUF models)
├── config.py               # Configuration settings
├── models.py               # API schemas
├── ollama_service.py       # Ollama integration
├── llamacpp_service.py     # LlamaCPP integration
├── text_analyzer.py        # Text utilities
├── client.py               # Python client library
├── example.py              # Usage examples
├── test_api.py             # API tests
├── requirements.txt        # Ollama dependencies
├── requirements-llamacpp.txt # LlamaCPP dependencies
├── README.md               # Full documentation
├── SETUP_GUIDE.md          # Detailed setup
└── .env.example            # Configuration template
```

## 💻 API Endpoints

### Health & Info
- `GET /health` - Service status
- `GET /models` - Available models
- `GET /model-info` - Current model info

### Generation
- `POST /generate` - Generate text
- `POST /generate-stream` - Stream generation

### Analysis
- `POST /analyze` - Analyze code
- `POST /summarize` - Summarize text

## 🐍 Python Usage Example

```python
from client import LocalLLMClient

client = LocalLLMClient()

# Generate code
result = client.generate(
    prompt="def factorial(n):",
    max_tokens=100,
    temperature=0.7,
)
print(result["generated_text"])

# Analyze code
analysis = client.analyze_code(
    code="def add(a, b):\n    return a + b",
    question="What does this do?"
)
print(analysis["analysis"])

# Summarize
summary = client.summarize(
    text="Long text here...",
    max_length=100,
)
print(summary["summary"])

client.close()
```

## 🔧 Advanced: Using LlamaCPP (More Control)

For maximum performance and direct model control:

```powershell
# Install with CUDA support
pip install -r requirements-llamacpp.txt

# Download a GGUF model from HuggingFace
# Place in models/ directory

# Edit config.py with model path
# Then run:
python main_llamacpp.py
```

## 📈 Performance Optimization

### Monitor GPU
```powershell
nvidia-smi -l 1  # Real-time GPU monitoring
```

### Reduce VRAM Usage
Edit `config.py`:
```python
CONTEXT_LENGTH = 1024  # Reduce from 2048
```

### Faster Inference
- Use smaller model (Phi instead of Mistral)
- Reduce max_tokens
- Use lower temperature

## 🎯 Use Cases You Can Build

1. **IDE Plugin** - Code completion and analysis
2. **Documentation Generator** - Auto-generate docs
3. **Code Reviewer** - Analyze code quality
4. **Learning Tool** - Explain concepts
5. **Document Processor** - Summarize PDFs/docs
6. **Q&A System** - Answer questions about your code

## 🆘 Troubleshooting

**Problem**: Service won't start
```powershell
# Make sure Ollama is running
ollama serve
```

**Problem**: Out of memory errors
```powershell
# Use smaller model or reduce context
ollama pull phi
# Edit CONTEXT_LENGTH in config.py
```

**Problem**: Slow inference
```powershell
# Check GPU usage
nvidia-smi

# Warm up model, check temp, reduce batch size
```

## 📚 Resources

- **Ollama Models**: https://ollama.ai/library
- **HuggingFace Models**: https://huggingface.co/models
- **TheBloke GGUF**: https://huggingface.co/TheBloke
- **FastAPI Docs**: https://fastapi.tiangolo.com
- **CUDA Setup**: https://developer.nvidia.com/cuda-downloads

## Next Steps

1. ✅ Install Ollama
2. ✅ Pull a model
3. ✅ Setup Python environment
4. ✅ Run the service
5. ✅ Test with API docs or example.py
6. 🚀 Build your own application!

## Need Help?

- Check **SETUP_GUIDE.md** for detailed instructions
- Review **README.md** for comprehensive documentation
- Look at **example.py** for code samples
- Run **test_api.py** to verify setup

---

**Happy coding! You now have a local AI assistant on your machine! 🎉**
