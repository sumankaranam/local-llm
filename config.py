"""
Configuration settings for Local LLM Inference Service
"""
import os
from typing import Optional

# ============================================================================
# Model Configuration
# ============================================================================

# Model selection
# Options: "phi", "mistral", "neural-chat", "deepseek-coder", "llama2"
DEFAULT_MODEL = "phi"

# Context window (tokens) - adjust based on your GPU memory
# Phi: 2048, Mistral: 8192, Llama2: 4096, Llama3.1: 8192
CONTEXT_LENGTH = 8192

# Maximum tokens to generate per request
MAX_TOKENS = 2048

# ============================================================================
# Ollama Configuration (if using Ollama)
# ============================================================================

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", DEFAULT_MODEL)

# ============================================================================
# LlamaCPP Configuration (if using LlamaCPP)
# ============================================================================

# Path to GGUF model file (download from HuggingFace)
# Example: ./models/phi-2.Q4_0.gguf
LLAMACPP_MODEL_PATH = os.getenv("LLAMACPP_MODEL_PATH", "./models/model.gguf")

# GPU layer count - how many layers to run on GPU
# -1 = all layers on GPU (if VRAM allows)
# For 6GB VRAM with 7B model: 20-30 layers
GPU_LAYERS = int(os.getenv("GPU_LAYERS", "-1"))

# Number of threads for CPU fallback
N_THREADS = int(os.getenv("N_THREADS", "-1"))

# Batch size
N_BATCH = int(os.getenv("N_BATCH", "512"))

# ============================================================================
# FastAPI Configuration
# ============================================================================

# Server host and port
HOST = os.getenv("HOST", "0.0.0.0")
PORT = int(os.getenv("PORT", "8000"))

# API documentation
API_TITLE = "Local LLM Inference Service"
API_DESCRIPTION = "Run open-source LLMs locally on your GPU"
API_VERSION = "1.0.0"

# ============================================================================
# Inference Parameters
# ============================================================================

# Default temperature (lower = more deterministic, higher = more creative)
DEFAULT_TEMPERATURE = 0.7

# Default top_p (nucleus sampling)
DEFAULT_TOP_P = 0.95

# Default top_k (top-k sampling)
DEFAULT_TOP_K = 40

# ============================================================================
# Performance & Optimization
# ============================================================================

# Enable GPU acceleration
USE_GPU = os.getenv("USE_GPU", "true").lower() == "true"

# GPU device ID (0 = first GPU)
GPU_DEVICE_ID = int(os.getenv("GPU_DEVICE_ID", "0"))

# Enable memory-efficient attention
ENABLE_ATTENTION = os.getenv("ENABLE_ATTENTION", "true").lower() == "true"

# ============================================================================
# Logging
# ============================================================================

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_FILE = os.getenv("LOG_FILE", "logs/app.log")

# ============================================================================
# Feature Flags
# ============================================================================

# Enable code analysis endpoint
ENABLE_CODE_ANALYSIS = True

# Enable text summarization
ENABLE_SUMMARIZATION = True

# Enable streaming responses
ENABLE_STREAMING = True

# ============================================================================
# Rate Limiting
# ============================================================================

# Max requests per minute per IP
RATE_LIMIT_REQUESTS = 60

# Timeout for inference (seconds)
INFERENCE_TIMEOUT = 300

# ============================================================================
# Model Download URLs (for reference)
# ============================================================================

MODEL_SOURCES = {
    "phi": "https://ollama.ai/library/phi",
    "mistral": "https://ollama.ai/library/mistral",
    "neural-chat": "https://ollama.ai/library/neural-chat",
    "deepseek-coder": "https://ollama.ai/library/deepseek-coder",
    "llama2": "https://ollama.ai/library/llama2",
}

# HuggingFace GGUF models for LlamaCPP
GGUF_SOURCES = {
    "phi-3-mini": "https://huggingface.co/microsoft/Phi-3-mini-4k-instruct-gguf",
    "mistral-7b": "https://huggingface.co/TheBloke/Mistral-7B-Instruct-v0.1-GGUF",
    "deepseek-coder": "https://huggingface.co/deepseek-ai/deepseek-coder-1b-base",
}
