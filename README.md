# Local LLM Inference Service

A simple, production-ready inference service for running open-source LLMs locally on NVIDIA GPUs (6GB VRAM).

## 🎯 Use Cases
- Free AI-powered code completion and analysis
- Text analysis and summarization
- Local document processing
- Privacy-first AI applications

## ⚡ Recommended Models for RTX 4050 (6GB VRAM)

| Model | Size | VRAM | Best For |
|-------|------|------|----------|
| Phi-3-mini | 3.8B | 2-3GB | General tasks, fastest |
| DeepSeek-Coder-1.3B | 1.3B | 1.5-2GB | Code generation |
| Mistral-7B-Instruct (Q4_0) | 7B | 4-5GB | Coding & analysis |
| Llama 2 7B (Q4_0) | 7B | 4-5GB | General purpose |

## 🚀 Quick Start

### Option 1: Using Ollama (Recommended for beginners)

1. **Install Ollama**: https://ollama.ai
2. **Pull a model**:
   ```bash
   ollama pull phi
   # or
   ollama pull mistral
   ```
3. **Run service**:
   ```bash
   python main.py
   ```

### Option 2: Using LlamaCPP (Recommended for advanced users)

1. **Install dependencies**:
   ```bash
   pip install -r requirements-llamacpp.txt
   ```
2. **Download a GGUF model** from HuggingFace
3. **Run service**:
   ```bash
   python main_llamacpp.py
   ```

## 📦 Installation

```bash
# Clone/setup the project
cd local_llm

# Create virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1  # Windows PowerShell

# Install dependencies
pip install -r requirements.txt

# Start the service
python main.py
```

## 🔌 API Usage

### Health Check
```bash
curl http://localhost:8000/health
```

### Generate Text
```bash
curl -X POST http://localhost:8000/generate \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "def fibonacci",
    "max_tokens": 100,
    "temperature": 0.7
  }'
```

### Code Analysis
```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "code": "def add(a, b):\n    return a + b",
    "question": "What does this function do?"
  }'
```

## 📊 Performance Tips

- **Quantization**: Use Q4_0 or Q5_0 GGUF models for best performance
- **Context**: Keep context length to 2048 tokens max
- **Batch Size**: Start with batch_size=1, increase gradually
- **GPU Memory**: Monitor with `nvidia-smi`

```bash
# Monitor GPU usage
nvidia-smi --query-gpu=name,memory.total,memory.used --format=csv,noheader -l 1
```

## 🛠 Project Structure

```
local_llm/
├── main.py                    # FastAPI service (Ollama)
├── main_llamacpp.py          # FastAPI service (LlamaCPP)
├── config.py                 # Configuration
├── models/
│   ├── request_models.py     # Pydantic models
│   └── response_models.py    # Response schemas
├── services/
│   ├── ollama_service.py     # Ollama integration
│   ├── llamacpp_service.py   # LlamaCPP integration
│   └── text_analyzer.py      # Text analysis utilities
├── utils/
│   └── logger.py             # Logging setup
├── requirements.txt          # Ollama dependencies
├── requirements-llamacpp.txt # LlamaCPP dependencies
└── examples/
    ├── test_api.py           # API testing
    └── client.py             # Python client library
```

## 🔍 Model Sources

- **HuggingFace**: https://huggingface.co/models (filter by GGUF)
- **Ollama Registry**: https://ollama.ai/library
- **GGML Quants**: https://huggingface.co/TheBloke (high quality quantizations)

## 📚 Resources

- Ollama Docs: https://github.com/ollama/ollama
- LlamaCPP: https://github.com/ggerganov/llama.cpp
- LlamaIndex: https://docs.llamaindex.ai/
- vLLM: https://docs.vllm.ai/

## ⚙️ Advanced Configuration

See `config.py` for detailed settings:
- Model paths
- Context window size
- GPU device selection
- Batch processing
- Temperature and sampling parameters

## 🐛 Troubleshooting

**Issue: CUDA out of memory**
- Reduce context length in config
- Use lower quantization (Q4_0 instead of Q5_0)
- Restart the service

**Issue: Slow inference**
- Check GPU utilization: `nvidia-smi`
- Reduce max_tokens
- Enable Flash Attention if supported

**Issue: Models not found**
- Check Ollama/model paths
- Verify internet connection for downloads
- Use `ollama list` to check available models

## 📝 License

MIT License - Use freely for personal and commercial projects
