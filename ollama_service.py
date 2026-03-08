"""
Ollama integration service for LLM inference
"""
import logging
import time
from typing import Generator, Optional
import httpx
import asyncio

logger = logging.getLogger(__name__)


class OllamaService:
    """Service for interacting with Ollama"""
    
    def __init__(self, base_url: str, model: str, timeout: int = 300):
        """
        Initialize Ollama service
        
        Args:
            base_url: Ollama server URL (e.g., http://localhost:11434)
            model: Model name (e.g., 'phi', 'mistral')
            timeout: Request timeout in seconds
        """
        self.base_url = base_url
        self.model = model
        self.timeout = timeout
        self.client = httpx.Client(timeout=timeout)
        
    async def check_health(self) -> bool:
        """Check if Ollama server is running"""
        try:
            async with httpx.AsyncClient(timeout=5) as client:
                response = await client.get(f"{self.base_url}/api/tags")
                return response.status_code == 200
        except Exception as e:
            logger.error(f"Ollama health check failed: {e}")
            return False
    
    async def get_available_models(self) -> list:
        """Get list of available models"""
        try:
            async with httpx.AsyncClient(timeout=10) as client:
                response = await client.get(f"{self.base_url}/api/tags")
                data = response.json()
                return [model["name"] for model in data.get("models", [])]
        except Exception as e:
            logger.error(f"Failed to get available models: {e}")
            return []
    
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
        Generate text using Ollama
        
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
        start_time = time.time()
        
        try:
            payload = {
                "model": self.model,
                "prompt": prompt,
                "stream": stream,
                "options": {
                    "temperature": temperature,
                    "top_k": top_k,
                    "top_p": top_p,
                    "num_predict": max_tokens,
                }
            }
            
            if stream:
                return await self._stream_generate(payload, start_time)
            else:
                return await self._non_stream_generate(payload, start_time)
                
        except Exception as e:
            logger.error(f"Generation failed: {e}")
            raise
    
    async def _non_stream_generate(self, payload: dict, start_time: float) -> dict:
        """Non-streaming generation"""
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            response = await client.post(
                f"{self.base_url}/api/generate",
                json=payload
            )
            response.raise_for_status()
            result = response.json()
            
            inference_time = (time.time() - start_time) * 1000
            
            return {
                "prompt": payload["prompt"],
                "generated_text": result.get("response", ""),
                "model": self.model,
                "tokens_generated": len(result.get("response", "").split()),
                "inference_time_ms": inference_time,
                "stop_reason": result.get("done", False) and "stop" or "max_tokens",
                "eval_count": result.get("eval_count", 0),
                "prompt_eval_count": result.get("prompt_eval_count", 0),
            }
    
    async def _stream_generate(
        self,
        payload: dict,
        start_time: float
    ) -> Generator:
        """Streaming generation"""
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                async with client.stream(
                    "POST",
                    f"{self.base_url}/api/generate",
                    json=payload
                ) as response:
                    response.raise_for_status()
                    
                    async for line in response.aiter_lines():
                        if line:
                            import json
                            chunk = json.loads(line)
                            yield {
                                "token": chunk.get("response", ""),
                                "done": chunk.get("done", False),
                            }
                            
        except Exception as e:
            logger.error(f"Streaming generation failed: {e}")
            raise
    
    async def embed(self, text: str) -> list:
        """
        Generate embeddings for text
        
        Args:
            text: Input text
            
        Returns:
            List of embeddings
        """
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.post(
                    f"{self.base_url}/api/embeddings",
                    json={"model": self.model, "prompt": text}
                )
                response.raise_for_status()
                result = response.json()
                return result.get("embedding", [])
                
        except Exception as e:
            logger.error(f"Embedding generation failed: {e}")
            raise
    
    async def pull_model(self, model_name: str) -> bool:
        """
        Pull a model from Ollama registry
        
        Args:
            model_name: Model name to pull
            
        Returns:
            True if successful
        """
        try:
            logger.info(f"Pulling model: {model_name}")
            async with httpx.AsyncClient(timeout=3600) as client:
                response = await client.post(
                    f"{self.base_url}/api/pull",
                    json={"name": model_name}
                )
                response.raise_for_status()
                logger.info(f"Successfully pulled model: {model_name}")
                return True
                
        except Exception as e:
            logger.error(f"Failed to pull model {model_name}: {e}")
            return False
    
    def close(self):
        """Close the client"""
        self.client.close()
    
    async def aclose(self):
        """Async close the client"""
        await self.client.aclose()
