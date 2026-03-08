# Visual Guides & Diagrams

## Project Structure Tree

```
local_llm/
│
├── 📄 QUICKSTART.md              ← START HERE! Quick 10-min setup
├── 📄 PROJECT_OVERVIEW.md        ← High-level project explanation
├── 📄 SETUP_GUIDE.md             ← Detailed setup instructions
├── 📄 COMMANDS.md                ← Command reference & cheat sheet
├── 📄 README.md                  ← Full technical documentation
│
├── 🐍 main.py                    ← FastAPI service (OLLAMA)
├── 🐍 main_llamacpp.py          ← FastAPI service (LLAMACPP)
├── 🐍 config.py                 ← All configuration settings
├── 🐍 models.py                 ← API schemas (Pydantic)
│
├── 🔌 Services/
│   ├── ollama_service.py        ← Ollama integration
│   ├── llamacpp_service.py      ← LlamaCPP integration
│   └── text_analyzer.py         ← Text utilities
│
├── 🧪 Testing & Examples/
│   ├── test_api.py              ← API test suite
│   ├── client.py                ← Python client library
│   └── example.py               ← Usage examples
│
├── ⚙️ Configuration/
│   ├── requirements.txt          ← Ollama dependencies
│   ├── requirements-llamacpp.txt ← LlamaCPP dependencies
│   ├── .env.example              ← Environment template
│   └── .gitignore                ← Git exclusions
│
├── 🐳 Dockerfile                 ← Docker container setup
└── 📁 models/                    ← Your GGUF models (if using LlamaCPP)
    └── (empty - add models here)
```

## Getting Started Flow

```
┌─────────────────┐
│  You Start Here │
└────────┬────────┘
         │
         ├─→ Read QUICKSTART.md
         │        ↓
         ├─→ Install Ollama
         │        ↓
         ├─→ ollama pull phi
         │        ↓
         ├─→ Setup Python venv
         │        ↓
         ├─→ pip install -r requirements.txt
         │        ↓
         ├─→ Run: ollama serve (Terminal 1)
         │        ↓
         ├─→ Run: python main.py (Terminal 2)
         │        ↓
         └─→ Open: http://localhost:8000/docs
                    ↓
              Start Testing! 🎉
```

## How Data Flows

```
Your Application Code
    ↓ (HTTP Request)
   [POST /generate]
    ↓
FastAPI Service (main.py)
    ↓
OllamaService (async)
    ↓ (HTTP to Ollama API)
Ollama Server
    ↓
[LLM Model in Memory]
    ↓
NVIDIA RTX 4050 GPU
    ↓ (GPU Computation)
Generated Tokens
    ↓
Response Chain (reverse)
    ↓
Your Application
    ↓
Output!
```

## Model Comparison Chart

```
Speed (higher = faster)
  ⚡⚡⚡⚡⚡ DeepSeek Coder (1.3B)
  ⚡⚡⚡⚡  Phi (3.8B)
  ⚡⚡⚡⚡  Neural Chat (7B)
  ⚡⚡⚡   Mistral (7B)

VRAM Usage (lower = better for 6GB)
  ▓ 1-2GB  DeepSeek Coder
  ▓▓ 2-3GB  Phi
  ▓▓▓ 3-4GB  Neural Chat
  ▓▓▓▓ 4-5GB  Mistral

Code Quality (higher = better for coding)
  ████ Mistral ← Best for coding
  ███░ Phi
  ███░ Neural Chat
  ██░░ DeepSeek Coder (specialized)

Recommendation for 6GB VRAM:
  🏆 Phi - Best overall balance
  🥈 Mistral - Better quality, slower
  🥉 DeepSeek Coder - Best for pure coding
```

## API Usage Pattern

```
Step 1: Check Health
┌──────────────────────┐
│ GET /health          │ → Check if service is up
└──────────────────────┘

Step 2: Generate Text
┌──────────────────────────────────────┐
│ POST /generate                       │
│ {                                    │
│   "prompt": "def hello",             │
│   "max_tokens": 100,                 │
│   "temperature": 0.7                 │
│ }                                    │
└──────────────────────────────────────┘
       ↓
┌──────────────────────────────────────┐
│ Response:                            │
│ {                                    │
│   "generated_text": "...",           │
│   "tokens_generated": 85,            │
│   "inference_time_ms": 3250.5        │
│ }                                    │
└──────────────────────────────────────┘

Step 3: Analyze Code
┌──────────────────────────────────────┐
│ POST /analyze                        │
│ {                                    │
│   "code": "...",                     │
│   "question": "What does this do?",  │
│   "language": "python"               │
│ }                                    │
└──────────────────────────────────────┘

Step 4: Summarize Text
┌──────────────────────────────────────┐
│ POST /summarize                      │
│ {                                    │
│   "text": "Long text...",            │
│   "max_length": 100,                 │
│   "style": "concise"                 │
│ }                                    │
└──────────────────────────────────────┘
```

## Performance Timeline

```
Typical inference on RTX 4050 with Phi model:

Time ├─────────────────────────────────────────→
     0ms: Request arrives
     │
     ├─ 100ms: Model processes prompt
     │
     ├─ 500ms: First token generated ← Time to first token
     │
     ├─ 1000ms: 20 tokens generated
     │
     ├─ 2000ms: 40 tokens generated
     │
     ├─ 3000ms: 60 tokens generated
     │
     └─ 3500ms: 100 tokens complete ✓

Total inference time: ~3.5 seconds for 100 tokens
= ~30 tokens/second on your RTX 4050
```

## VRAM Usage Breakdown

```
RTX 4050: 6GB Total VRAM
│
├─ System/Driver: 500MB
│
├─ Model (Phi 3.8B Q4_0): 2.5GB
│  └─ Loaded in GPU memory for fast access
│
├─ Context Window (2048 tokens): 1GB
│  └─ Space for input + output
│
├─ Working Memory (operations): 500MB
│  └─ For computations during inference
│
└─ Headroom: 1.5GB
   └─ Buffer for safety, OS needs
```

## When to Choose Which Option

```
                    ┌──────────────────────────────────┐
                    │  CHOOSE OPTION                   │
                    └──────────────────────────────────┘

               /                                        \

        OLLAMA                                    LlamaCPP
      (main.py)                              (main_llamacpp.py)

✓ Beginner friendly                     ✓ More control
✓ Auto updates                          ✓ Better performance  
✓ Easy model management                 ✓ Direct model tuning
✓ Lower setup friction                  ✓ Offline inference
✗ Less customizable                     ✗ Requires compilation
✗ Less visible control                  ✗ Steeper learning curve

USE IF:                                USE IF:
• First time                           • Advanced user
• Want simplicity                      • Need optimization
• Don't want to compile                • Want max control
• Learning project                     • Building production app
```

## File Dependency Graph

```
main.py
├── config.py
├── models.py (Pydantic schemas)
├── ollama_service.py
│   └── httpx (external)
└── text_analyzer.py

main_llamacpp.py
├── config.py
├── models.py
├── llamacpp_service.py
│   └── llama-cpp-python (external)
└── text_analyzer.py

client.py
└── httpx (external)

test_api.py
└── httpx (external)

example.py
└── client.py
    └── httpx (external)
```

## Development vs Production Setup

```
DEVELOPMENT (Your Laptop)           PRODUCTION (Server)
┌──────────────────────────┐        ┌──────────────────────────┐
│ ├─ main.py               │        │ ├─ Docker Container      │
│ ├─ Hot reload enabled    │        │ ├─ Load balanced         │
│ ├─ Debug logging         │        │ ├─ Multiple instances    │
│ ├─ Console output        │        │ ├─ Metrics collection    │
│ └─ Local 0.0.0.0:8000    │        │ ├─ Rate limiting         │
│                          │        │ └─ Reverse proxy         │
│ Access:                  │        │                          │
│ localhost:8000/docs      │        │ Access: API gateway      │
└──────────────────────────┘        └──────────────────────────┘
```

## Quick Reference Keyboard Shortcuts

```
Terminal Shortcuts:
  Ctrl+C        Stop running process
  Ctrl+L        Clear terminal
  Tab           Auto-complete
  Up Arrow      Previous command

PowerShell Specific:
  Ctrl+Shift+C  Copy
  Ctrl+Shift+V  Paste
  
File Navigation:
  cd            Change directory
  ls            List files
  mkdir         Create directory
  cat           View file content

Python/API Testing:
  http://localhost:8000/docs   Interactive API docs
  http://localhost:8000/redoc  Alternative docs
```

## Memory Layout During Inference

```
GPU Memory (6GB) during inference:

4096 MB ├─────────────────────────┤
        │  Model Weights          │  ← Phi model loaded
        │  (3.8B parameters)      │
        ├─────────────────────────┤
2048 MB │  KV Cache (context)     │  ← Prompt + generated tokens
        │  (2048 token context)   │
        ├─────────────────────────┤
1024 MB │  Computation Buffer      │  ← Intermediate results
        │  & Working Memory       │
        ├─────────────────────────┤
512 MB  │  System & Driver        │  ← OS overhead
        └─────────────────────────┘
0 MB
```

---

These diagrams should help you visualize how everything works!
