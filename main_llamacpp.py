"""
FastAPI application using LlamaCPP for GGUF model inference
"""
import logging
import sys
import os
from contextlib import asynccontextmanager
from typing import AsyncGenerator

from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

import config
from models import (
    GenerateRequest, GenerateResponse, HealthResponse, ModelInfoResponse,
    CodeAnalysisRequest, CodeAnalysisResponse,
    SummarizationRequest, SummarizationResponse, ErrorResponse
)
from llamacpp_service import LlamaCPPService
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

llamacpp_service: LlamaCPPService = None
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
    logger.info("Starting Local LLM Inference Service (LlamaCPP)...")
    global llamacpp_service
    
    try:
        # Check if model file exists
        if not os.path.exists(config.LLAMACPP_MODEL_PATH):
            raise FileNotFoundError(
                f"Model file not found: {config.LLAMACPP_MODEL_PATH}\\n"
                f"Download a GGUF model from HuggingFace:\\n"
                f"1. Visit: https://huggingface.co/TheBloke\\n"
                f"2. Download a GGUF file (e.g., mistral-7b-instruct.Q4_0.gguf)\\n"
                f"3. Place it in the models/ directory"
            )
        
        llamacpp_service = LlamaCPPService(
            model_path=config.LLAMACPP_MODEL_PATH,
            gpu_layers=config.GPU_LAYERS,
            n_threads=config.N_THREADS,
            n_batch=config.N_BATCH,
            n_ctx=config.CONTEXT_LENGTH,
        )
        
        logger.info("Model loaded successfully")
        model_info = llamacpp_service.get_model_info()
        logger.info(f"Model info: {model_info}")
        
    except Exception as e:
        logger.error(f"Startup error: {e}")
        raise
    
    yield
    
    # Shutdown
    logger.info("Shutting down Local LLM Inference Service...")
    if llamacpp_service:
        llamacpp_service.close()


# ============================================================================
# FastAPI App Setup
# ============================================================================

app = FastAPI(
    title=config.API_TITLE,
    description=config.API_DESCRIPTION,
    version=config.API_VERSION,
    lifespan=lifespan,
)

# Add CORS middleware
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
    """Health check endpoint"""
    try:
        if not llamacpp_service:
            raise HTTPException(status_code=503, detail="Service not initialized")
        
        is_healthy = await llamacpp_service.check_health()
        if not is_healthy:
            raise HTTPException(status_code=503, detail="Model not loaded")
        
        return HealthResponse(
            status="healthy",
            model="LlamaCPP Model",
            version=config.API_VERSION,
            gpu_available=config.USE_GPU,
            context_length=config.CONTEXT_LENGTH,
        )
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        raise


@app.get("/model-info", response_model=ModelInfoResponse)
async def get_model_info() -> ModelInfoResponse:
    """Get current model information"""
    if not llamacpp_service:
        raise HTTPException(status_code=503, detail="Service not initialized")
    
    info = llamacpp_service.get_model_info()
    return ModelInfoResponse(
        name=os.path.basename(config.LLAMACPP_MODEL_PATH),
        type="GGUF Model",
        parameters=0,
        context_length=config.CONTEXT_LENGTH,
        quantization="auto-detected",
        framework="LlamaCPP",
    )


# ============================================================================
# Generation Endpoints
# ============================================================================

@app.post("/generate", response_model=GenerateResponse)
async def generate(request: GenerateRequest) -> GenerateResponse:
    """Generate text using the LLM"""
    try:
        if not llamacpp_service:
            raise HTTPException(status_code=503, detail="Service not initialized")
        
        logger.info(f"Generating text for prompt: {request.prompt[:50]}...")
        
        result = await llamacpp_service.generate(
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


# ============================================================================
# Code Analysis Endpoints
# ============================================================================

@app.post("/analyze", response_model=CodeAnalysisResponse)
async def analyze_code(request: CodeAnalysisRequest) -> CodeAnalysisResponse:
    """Analyze code using the LLM"""
    try:
        if not llamacpp_service:
            raise HTTPException(status_code=503, detail="Service not initialized")
        
        prompt = f"""Analyze the following {request.language} code:

\\`\\`\\`{request.language}
{request.code}
\\`\\`\\`

Question: {request.question}

Answer concisely:"""
        
        logger.info(f"Analyzing {request.language} code...")
        
        result = await llamacpp_service.generate(
            prompt=prompt,
            max_tokens=500,
            temperature=0.3,
            stream=False,
        )
        
        return CodeAnalysisResponse(
            code=request.code,
            question=request.question,
            analysis=result["generated_text"],
            language=request.language,
            inference_time_ms=result["inference_time_ms"],
        )
    
    except Exception as e:
        logger.error(f"Code analysis failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================================
# Summarization Endpoints
# ============================================================================

@app.post("/summarize", response_model=SummarizationResponse)
async def summarize(request: SummarizationRequest) -> SummarizationResponse:
    """Summarize text using the LLM"""
    try:
        if not llamacpp_service:
            raise HTTPException(status_code=503, detail="Service not initialized")
        
        prompt = f"""Summarize the following text in a {request.style} manner (max {request.max_length} tokens):

{request.text}

Summary:"""
        
        logger.info(f"Summarizing text ({request.style} style)...")
        
        result = await llamacpp_service.generate(
            prompt=prompt,
            max_tokens=request.max_length,
            temperature=0.5,
            stream=False,
        )
        
        summary = result["generated_text"].strip()
        
        return SummarizationResponse(
            original_text=request.text,
            summary=summary,
            original_length=len(request.text),
            summary_length=len(summary),
            compression_ratio=len(summary) / len(request.text) if request.text else 0,
        )
    
    except Exception as e:
        logger.error(f"Summarization failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))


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
            "generate": "POST /generate",
            "analyze": "POST /analyze",
            "summarize": "POST /summarize",
        }
    }


# ============================================================================
# Main
# ============================================================================

if __name__ == "__main__":
    os.makedirs("logs", exist_ok=True)
    os.makedirs("models", exist_ok=True)
    
    logger.info(f"Starting server on {config.HOST}:{config.PORT}")
    logger.info(f"API Docs available at http://{config.HOST}:{config.PORT}/docs")
    
    uvicorn.run(
        app,
        host=config.HOST,
        port=config.PORT,
        log_level=config.LOG_LEVEL.lower(),
    )
