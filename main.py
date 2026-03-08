"""
Main FastAPI application for Local LLM Inference Service
Uses Ollama for easy model management
"""
import logging
import sys
from contextlib import asynccontextmanager
from typing import AsyncGenerator

from fastapi import FastAPI, HTTPException, BackgroundTasks, WebSocket
from fastapi.responses import StreamingResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

import config
from models import (
    GenerateRequest, GenerateResponse, HealthResponse, ModelInfoResponse,
    CodeAnalysisRequest, CodeAnalysisResponse,
    SummarizationRequest, SummarizationResponse, ErrorResponse
)
from ollama_service import OllamaService
from text_analyzer import TextAnalyzer

# ============================================================================
# Setup Logging
# ============================================================================

logging.basicConfig(
    level=getattr(logging, config.LOG_LEVEL),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.StreamHandler(sys.stdout),
    ]
)

logger = logging.getLogger(__name__)

# ============================================================================
# Global State
# ============================================================================

ollama_service: OllamaService = None
text_analyzer: TextAnalyzer = TextAnalyzer()


# ============================================================================
# Lifecycle Events
# ============================================================================

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    FastAPI lifespan context manager
    Handles startup and shutdown events
    """
    # Startup
    logger.info("Starting Local LLM Inference Service...")
    global ollama_service
    
    try:
        ollama_service = OllamaService(
            base_url=config.OLLAMA_BASE_URL,
            model=config.OLLAMA_MODEL
        )
        
        # Check if Ollama is running
        health = await ollama_service.check_health()
        if not health:
            logger.error(f"Ollama server not running at {config.OLLAMA_BASE_URL}")
            logger.error("Please start Ollama with: ollama serve")
            raise RuntimeError("Ollama server not available")
        
        logger.info(f"Connected to Ollama at {config.OLLAMA_BASE_URL}")
        
        # List available models
        models = await ollama_service.get_available_models()
        logger.info(f"Available models: {models}")
        
        if config.OLLAMA_MODEL not in models:
            logger.warning(f"Model {config.OLLAMA_MODEL} not available")
            logger.info(f"Pulling model {config.OLLAMA_MODEL}...")
            await ollama_service.pull_model(config.OLLAMA_MODEL)
        
    except Exception as e:
        logger.error(f"Startup error: {e}")
        raise
    
    yield
    
    # Shutdown
    logger.info("Shutting down Local LLM Inference Service...")
    if ollama_service:
        await ollama_service.aclose()


# ============================================================================
# FastAPI App Setup
# ============================================================================

app = FastAPI(
    title=config.API_TITLE,
    description=config.API_DESCRIPTION,
    version=config.API_VERSION,
    lifespan=lifespan,
)

# Add CORS middleware for local development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============================================================================
# Health & Info Endpoints
# ============================================================================

@app.get("/health", response_model=HealthResponse)
async def health_check() -> HealthResponse:
    """
    Health check endpoint
    Returns service status and model information
    """
    try:
        if not ollama_service:
            raise HTTPException(status_code=503, detail="Service not initialized")
        
        is_healthy = await ollama_service.check_health()
        if not is_healthy:
            raise HTTPException(status_code=503, detail="Ollama server not responding")
        
        return HealthResponse(
            status="healthy",
            model=config.OLLAMA_MODEL,
            version=config.API_VERSION,
            gpu_available=config.USE_GPU,
            context_length=config.CONTEXT_LENGTH,
        )
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        raise


@app.get("/models", response_model=dict)
async def list_models() -> dict:
    """Get list of available models"""
    try:
        models = await ollama_service.get_available_models()
        return {
            "models": models,
            "current_model": config.OLLAMA_MODEL,
            "total_models": len(models),
        }
    except Exception as e:
        logger.error(f"Failed to list models: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/model-info", response_model=ModelInfoResponse)
async def get_model_info() -> ModelInfoResponse:
    """Get current model information"""
    return ModelInfoResponse(
        name=config.OLLAMA_MODEL,
        type="Mistral/Phi/LLama class",
        parameters=0,  # Would need to fetch from model
        context_length=config.CONTEXT_LENGTH,
        quantization="auto",
        framework="Ollama",
    )


# ============================================================================
# Generation Endpoints
# ============================================================================

@app.post("/generate", response_model=GenerateResponse)
async def generate(request: GenerateRequest) -> GenerateResponse:
    """
    Generate text using the LLM
    
    Example:
    ```json
    {
        "prompt": "def fibonacci",
        "max_tokens": 100,
        "temperature": 0.7
    }
    ```
    """
    try:
        if not ollama_service:
            raise HTTPException(status_code=503, detail="Service not initialized")
        
        logger.info(f"Generating text for prompt: {request.prompt[:50]}...")
        
        result = await ollama_service.generate(
            prompt=request.prompt,
            max_tokens=request.max_tokens,
            temperature=request.temperature,
            top_p=request.top_p,
            top_k=request.top_k,
            stream=False,
        )
        
        return GenerateResponse(**result)
    
    except Exception as e:
        logger.error(f"Generation failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/generate-stream")
async def generate_stream(request: GenerateRequest):
    """
    Generate text with streaming response
    
    Returns: Server-Sent Events stream
    """
    try:
        if not ollama_service:
            raise HTTPException(status_code=503, detail="Service not initialized")
        
        async def event_generator() -> AsyncGenerator[str, None]:
            async for chunk in await ollama_service.generate(
                prompt=request.prompt,
                max_tokens=request.max_tokens,
                temperature=request.temperature,
                top_p=request.top_p,
                top_k=request.top_k,
                stream=True,
            ):
                import json
                yield f"data: {json.dumps(chunk)}\\n\\n"
        
        return StreamingResponse(
            event_generator(),
            media_type="text/event-stream"
        )
    
    except Exception as e:
        logger.error(f"Stream generation failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================================
# Code Analysis Endpoints
# ============================================================================

@app.post("/analyze", response_model=CodeAnalysisResponse)
async def analyze_code(request: CodeAnalysisRequest) -> CodeAnalysisResponse:
    """
    Analyze code using the LLM
    
    Example:
    ```json
    {
        "code": "def add(a, b):\\n    return a + b",
        "question": "What does this function do?",
        "language": "python"
    }
    ```
    """
    try:
        if not ollama_service:
            raise HTTPException(status_code=503, detail="Service not initialized")
        
        # Create analysis prompt
        prompt = f"""Analyze the following {request.language} code:

\\`\\`\\`{request.language}
{request.code}
\\`\\`\\`

Question: {request.question}

Answer concisely:"""
        
        logger.info(f"Analyzing {request.language} code...")
        
        result = await ollama_service.generate(
            prompt=prompt,
            max_tokens=500,
            temperature=0.3,  # Lower temperature for code analysis
            stream=False,
        )
        
        response = CodeAnalysisResponse(
            code=request.code,
            question=request.question,
            analysis=result["generated_text"],
            language=request.language,
            inference_time_ms=result["inference_time_ms"],
        )
        
        return response
    
    except Exception as e:
        logger.error(f"Code analysis failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================================
# Summarization Endpoints
# ============================================================================

@app.post("/summarize", response_model=SummarizationResponse)
async def summarize(request: SummarizationRequest) -> SummarizationResponse:
    """
    Summarize text using the LLM
    
    Example:
    ```json
    {
        "text": "Long text here...",
        "max_length": 150,
        "style": "concise"
    }
    ```
    """
    try:
        if not ollama_service:
            raise HTTPException(status_code=503, detail="Service not initialized")
        
        prompt = f"""Summarize the following text in a {request.style} manner (max {request.max_length} tokens):

{request.text}

Summary:"""
        
        logger.info(f"Summarizing text ({request.style} style)...")
        
        result = await ollama_service.generate(
            prompt=prompt,
            max_tokens=request.max_length,
            temperature=0.5,
            stream=False,
        )
        
        summary = result["generated_text"].strip()
        
        response = SummarizationResponse(
            original_text=request.text,
            summary=summary,
            original_length=len(request.text),
            summary_length=len(summary),
            compression_ratio=len(summary) / len(request.text) if request.text else 0,
        )
        
        return response
    
    except Exception as e:
        logger.error(f"Summarization failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================================
# GPU Stats Endpoint
# ============================================================================

@app.get("/gpu-stats")
async def get_gpu_stats() -> dict:
    """
    Get current GPU statistics
    Returns GPU utilization, memory usage, temperature, and power consumption
    """
    try:
        import subprocess
        
        result = subprocess.run(
            ["nvidia-smi", "--query-gpu=utilization.gpu,memory.used,memory.total,temperature.gpu,power.draw", 
             "--format=csv,nounits,noheader"],
            capture_output=True,
            text=True,
            timeout=5
        )
        
        if result.returncode == 0:
            parts = result.stdout.strip().split(',')
            if len(parts) >= 5:
                gpu_util = float(parts[0].strip())
                mem_used = float(parts[1].strip())
                mem_total = float(parts[2].strip())
                temp = float(parts[3].strip())
                power = float(parts[4].strip())
                
                return {
                    "gpu_util": gpu_util,
                    "mem_used": mem_used,
                    "mem_total": mem_total,
                    "mem_percent": (mem_used / mem_total * 100) if mem_total > 0 else 0,
                    "temp": temp,
                    "power": power,
                    "status": "healthy"
                }
        
        return {
            "status": "error",
            "message": "Could not retrieve GPU stats"
        }
    
    except Exception as e:
        logger.warning(f"GPU stats retrieval failed: {e}")
        return {
            "status": "error",
            "message": str(e)
        }


# ============================================================================
# Error Handlers
# ============================================================================

@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    """Handle HTTP exceptions"""
    return JSONResponse(
        status_code=exc.status_code,
        content=ErrorResponse(
            error=exc.detail,
            detail=str(exc.detail),
            code=str(exc.status_code),
        ).dict(),
    )


@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    """Handle general exceptions"""
    logger.error(f"Unhandled exception: {exc}")
    return JSONResponse(
        status_code=500,
        content=ErrorResponse(
            error="Internal Server Error",
            detail=str(exc),
            code="500",
        ).dict(),
    )


# ============================================================================
# Root Endpoints
# ============================================================================

@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "name": config.API_TITLE,
        "version": config.API_VERSION,
        "docs": "/docs",
        "health": "/health",
        "endpoints": {
            "health": "GET /health",
            "models": "GET /models",
            "generate": "POST /generate",
            "generate_stream": "POST /generate-stream",
            "analyze": "POST /analyze",
            "summarize": "POST /summarize",
        }
    }


# ============================================================================
# Main
# ============================================================================

if __name__ == "__main__":
    import os
    os.makedirs("logs", exist_ok=True)
    
    logger.info(f"Starting server on {config.HOST}:{config.PORT}")
    logger.info(f"API Docs available at http://{config.HOST}:{config.PORT}/docs")
    
    uvicorn.run(
        app,
        host=config.HOST,
        port=config.PORT,
        log_level=config.LOG_LEVEL.lower(),
    )
