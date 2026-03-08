"""
Pydantic models for API requests and responses
"""
from typing import Optional, List
from pydantic import BaseModel, Field


# ============================================================================
# Request Models
# ============================================================================

class GenerateRequest(BaseModel):
    """Request model for text generation"""
    
    prompt: str = Field(
        ...,
        description="Input prompt for generation",
        min_length=1,
        max_length=4000
    )
    
    max_tokens: int = Field(
        default=256,
        ge=1,
        le=2048,
        description="Maximum tokens to generate"
    )
    
    temperature: float = Field(
        default=0.7,
        ge=0.0,
        le=2.0,
        description="Temperature for sampling (0.0 = deterministic, 2.0 = creative)"
    )
    
    top_p: float = Field(
        default=0.95,
        ge=0.0,
        le=1.0,
        description="Nucleus sampling parameter"
    )
    
    top_k: int = Field(
        default=40,
        ge=0,
        le=100,
        description="Top-k sampling parameter"
    )
    
    model: Optional[str] = Field(
        default=None,
        description="Model name override"
    )
    
    stream: bool = Field(
        default=False,
        description="Enable streaming response"
    )


class CodeAnalysisRequest(BaseModel):
    """Request model for code analysis"""
    
    code: str = Field(
        ...,
        description="Code to analyze",
        min_length=1,
        max_length=8000
    )
    
    question: str = Field(
        ...,
        description="Question about the code",
        min_length=1,
        max_length=500
    )
    
    language: Optional[str] = Field(
        default="python",
        description="Programming language"
    )


class SummarizationRequest(BaseModel):
    """Request model for text summarization"""
    
    text: str = Field(
        ...,
        description="Text to summarize",
        min_length=10,
        max_length=10000
    )
    
    max_length: int = Field(
        default=150,
        ge=20,
        le=1000,
        description="Maximum summary length"
    )
    
    style: str = Field(
        default="concise",
        description="Summary style: 'concise', 'detailed', or 'bullet-points'"
    )


class BatchGenerateRequest(BaseModel):
    """Request model for batch generation"""
    
    prompts: List[str] = Field(
        ...,
        description="List of prompts",
        min_items=1,
        max_items=10
    )
    
    max_tokens: int = Field(default=256, ge=1, le=2048)
    temperature: float = Field(default=0.7, ge=0.0, le=2.0)


# ============================================================================
# Response Models
# ============================================================================

class GenerateResponse(BaseModel):
    """Response model for text generation"""
    
    prompt: str = Field(description="Input prompt")
    generated_text: str = Field(description="Generated text")
    model: str = Field(description="Model used")
    tokens_generated: int = Field(description="Number of tokens generated")
    inference_time_ms: float = Field(description="Inference time in milliseconds")
    stop_reason: str = Field(description="Reason generation stopped")


class StreamResponse(BaseModel):
    """Response model for streaming generation"""
    
    token: str = Field(description="Generated token")
    token_id: int = Field(description="Token ID")
    total_tokens: int = Field(description="Total tokens generated so far")


class CodeAnalysisResponse(BaseModel):
    """Response model for code analysis"""
    
    code: str = Field(description="Original code")
    question: str = Field(description="Question asked")
    analysis: str = Field(description="Analysis result")
    language: str = Field(description="Programming language")
    inference_time_ms: float = Field(description="Inference time in milliseconds")


class SummarizationResponse(BaseModel):
    """Response model for summarization"""
    
    original_text: str = Field(description="Original text")
    summary: str = Field(description="Generated summary")
    original_length: int = Field(description="Original text length")
    summary_length: int = Field(description="Summary length")
    compression_ratio: float = Field(description="Compression ratio")


class HealthResponse(BaseModel):
    """Response model for health check"""
    
    status: str = Field(description="Service status")
    model: str = Field(description="Current model")
    version: str = Field(description="API version")
    gpu_available: bool = Field(description="GPU availability")
    context_length: int = Field(description="Context window size")


class ModelInfoResponse(BaseModel):
    """Response model for model info"""
    
    name: str = Field(description="Model name")
    type: str = Field(description="Model type")
    parameters: int = Field(description="Number of parameters")
    context_length: int = Field(description="Context window")
    quantization: Optional[str] = Field(description="Quantization type")
    framework: str = Field(description="Inference framework (Ollama/LlamaCPP)")


class ErrorResponse(BaseModel):
    """Response model for errors"""
    
    error: str = Field(description="Error message")
    detail: str = Field(description="Error details")
    code: str = Field(description="Error code")
