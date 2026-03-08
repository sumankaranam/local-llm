"""
LlamaCPP integration service for running GGUF models
"""
import logging
import time
from typing import Optional, AsyncGenerator
import asyncio

logger = logging.getLogger(__name__)

try:
    from llama_cpp import Llama
    LLAMACPP_AVAILABLE = True
except ImportError:
    LLAMACPP_AVAILABLE = False
    logger.warning("llama-cpp-python not installed. Install with: pip install llama-cpp-python")


class LlamaCPPService:
    """Service for inference using LlamaCPP"""
    
    def __init__(
        self,
        model_path: str,
        gpu_layers: int = -1,
        n_threads: int = -1,
        n_batch: int = 512,
        n_ctx: int = 2048,
    ):
        """
        Initialize LlamaCPP service
        
        Args:
            model_path: Path to GGUF model file
            gpu_layers: Number of layers to run on GPU (-1 = all)
            n_threads: Number of threads (-1 = auto)
            n_batch: Batch size
            n_ctx: Context window size
        """
        if not LLAMACPP_AVAILABLE:
            raise ImportError("llama-cpp-python is not installed")
        
        self.model_path = model_path
        self.gpu_layers = gpu_layers
        self.n_threads = n_threads
        self.n_batch = n_batch
        self.n_ctx = n_ctx
        self.model = None
        
        self._load_model()
    
    def _load_model(self):
        """Load the GGUF model"""
        try:
            logger.info(f"Loading model from {self.model_path}")
            
            self.model = Llama(
                model_path=self.model_path,
                n_gpu_layers=self.gpu_layers,
                n_threads=self.n_threads,
                n_batch=self.n_batch,
                n_ctx=self.n_ctx,
                verbose=True,
            )
            
            logger.info("Model loaded successfully")
            
        except FileNotFoundError:
            raise FileNotFoundError(f"Model file not found: {self.model_path}")
        except Exception as e:
            logger.error(f"Failed to load model: {e}")
            raise
    
    async def check_health(self) -> bool:
        """Check if model is loaded"""
        return self.model is not None
    
    async def generate(
        self,
        prompt: str,
        max_tokens: int = 256,
        temperature: float = 0.7,
        top_p: float = 0.95,
        top_k: int = 40,
        stream: bool = False,
    ) -> dict:
        """
        Generate text using LlamaCPP
        
        Args:
            prompt: Input prompt
            max_tokens: Maximum tokens to generate
            temperature: Sampling temperature
            top_p: Nucleus sampling parameter
            top_k: Top-k sampling parameter
            stream: Enable streaming
            
        Returns:
            Dictionary with generated text and metadata
        """
        if not self.model:
            raise RuntimeError("Model not loaded")
        
        start_time = time.time()
        
        try:
            # Run in thread pool to avoid blocking
            loop = asyncio.get_event_loop()
            
            if stream:
                return await self._stream_generate_async(
                    prompt, max_tokens, temperature, top_p, top_k, start_time, loop
                )
            else:
                return await loop.run_in_executor(
                    None,
                    self._non_stream_generate,
                    prompt, max_tokens, temperature, top_p, top_k, start_time
                )
        
        except Exception as e:
            logger.error(f"Generation failed: {e}")
            raise
    
    def _non_stream_generate(
        self,
        prompt: str,
        max_tokens: int,
        temperature: float,
        top_p: float,
        top_k: int,
        start_time: float,
    ) -> dict:
        """Non-streaming generation"""
        result = self.model.create_completion(
            prompt=prompt,
            max_tokens=max_tokens,
            temperature=temperature,
            top_p=top_p,
            top_k=top_k,
            stop=["\\n\\n"],
        )
        
        inference_time = (time.time() - start_time) * 1000
        generated_text = result["choices"][0]["text"]
        
        return {
            "prompt": prompt,
            "generated_text": generated_text,
            "model": "llama-cpp",
            "tokens_generated": len(generated_text.split()),
            "inference_time_ms": inference_time,
            "stop_reason": result["choices"][0].get("finish_reason", "stop"),
            "usage": result.get("usage", {}),
        }
    
    async def _stream_generate_async(
        self,
        prompt: str,
        max_tokens: int,
        temperature: float,
        top_p: float,
        top_k: int,
        start_time: float,
        loop,
    ) -> AsyncGenerator:
        """Streaming generation"""
        def _stream():
            for chunk in self.model.create_completion(
                prompt=prompt,
                max_tokens=max_tokens,
                temperature=temperature,
                top_p=top_p,
                top_k=top_k,
                stream=True,
                stop=["\\n\\n"],
            ):
                yield chunk
        
        for chunk in _stream():
            await asyncio.sleep(0)  # Allow other tasks to run
            token_text = chunk["choices"][0]["text"]
            yield {
                "token": token_text,
                "done": False,
            }
    
    async def embed(self, text: str) -> list:
        """
        Generate embeddings for text
        
        Args:
            text: Input text
            
        Returns:
            List of embeddings
        """
        if not self.model:
            raise RuntimeError("Model not loaded")
        
        try:
            loop = asyncio.get_event_loop()
            return await loop.run_in_executor(
                None,
                self.model.embed,
                text
            )
        except Exception as e:
            logger.error(f"Embedding generation failed: {e}")
            raise
    
    def close(self):
        """Close the model"""
        if self.model:
            # LlamaCPP doesn't have explicit close, but we can free memory
            del self.model
            self.model = None
    
    def get_model_info(self) -> dict:
        """Get model information"""
        if not self.model:
            return {}
        
        return {
            "model_path": self.model_path,
            "context_length": self.n_ctx,
            "gpu_layers": self.gpu_layers,
            "n_threads": self.n_threads,
            "n_batch": self.n_batch,
        }
