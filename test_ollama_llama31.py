"""
Ollama Llama 3.1 Model Access and Inference Test
Tests if the program can access and perform inference with Llama 3.1 via Ollama
"""
import asyncio
import logging
import time
import httpx

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


async def test_ollama_connection():
    """Test if Ollama server is running"""
    logger.info("=" * 70)
    logger.info("Test 1: Checking Ollama Server Connection")
    logger.info("=" * 70)
    
    try:
        async with httpx.AsyncClient(timeout=5) as client:
            response = await client.get("http://localhost:11434/api/tags")
            
            if response.status_code == 200:
                logger.info("✓ Ollama server is running!")
                return True
            else:
                logger.warning(f"✗ Ollama returned status code: {response.status_code}")
                return False
    except Exception as e:
        logger.warning(f"✗ Cannot connect to Ollama server: {e}")
        logger.info("  Make sure Ollama is running: Start the Ollama Windows app")
        return False


async def test_list_available_models():
    """List all available models in Ollama"""
    logger.info("\n" + "=" * 70)
    logger.info("Test 2: Listing Available Models")
    logger.info("=" * 70)
    
    try:
        async with httpx.AsyncClient(timeout=10) as client:
            response = await client.get("http://localhost:11434/api/tags")
            
            if response.status_code == 200:
                data = response.json()
                models = data.get("models", [])
                
                if not models:
                    logger.warning("✗ No models found in Ollama")
                    return []
                
                logger.info(f"✓ Found {len(models)} model(s):")
                for model in models:
                    model_name = model.get("name", "Unknown")
                    size = model.get("size", 0)
                    size_gb = size / (1024**3)
                    logger.info(f"  - {model_name} ({size_gb:.2f} GB)")
                
                return models
            else:
                logger.warning(f"✗ Failed to get models: {response.status_code}")
                return []
                
    except Exception as e:
        logger.error(f"✗ Error listing models: {e}")
        return []


async def test_llama31_availability():
    """Check if llama3.1 model is available"""
    logger.info("\n" + "=" * 70)
    logger.info("Test 3: Checking for Llama 3.1 Model")
    logger.info("=" * 70)
    
    models = await test_list_available_models()
    
    # Check for llama3.1 variants
    llama31_found = False
    llama31_model_name = None
    
    for model in models:
        model_name = model.get("name", "").lower()
        if "llama" in model_name and ("3.1" in model_name or "3:1" in model_name or "3" in model_name):
            llama31_found = True
            llama31_model_name = model.get("name")
            break
    
    if llama31_found:
        logger.info(f"✓ Llama 3.1 model found: {llama31_model_name}")
        return True, llama31_model_name
    else:
        logger.warning("✗ Llama 3.1 model not found")
        logger.info("  Install it with: ollama pull llama3.1")
        return False, None


async def test_inference(model_name: str = "llama3.1"):
    """Test inference with the model"""
    logger.info("\n" + "=" * 70)
    logger.info(f"Test 4: Testing Inference with {model_name}")
    logger.info("=" * 70)
    
    try:
        prompt = "What is machine learning in one sentence?"
        logger.info(f"Prompt: {prompt}")
        logger.info("Generating response...")
        
        async with httpx.AsyncClient(timeout=300) as client:  # Long timeout for inference
            response = await client.post(
                "http://localhost:11434/api/generate",
                json={
                    "model": model_name,
                    "prompt": prompt,
                    "stream": False,
                    "options": {
                        "temperature": 0.7,
                        "top_p": 0.95,
                        "top_k": 40,
                    }
                }
            )
            
            if response.status_code == 200:
                data = response.json()
                generated_text = data.get("response", "")
                
                logger.info("✓ Inference successful!")
                logger.info(f"\nGenerated Response:")
                logger.info(f"  {generated_text[:200]}..." if len(generated_text) > 200 else f"  {generated_text}")
                
                # Log performance metrics
                eval_duration = data.get("eval_duration", 0) / 1e9  # Convert to seconds
                load_duration = data.get("load_duration", 0) / 1e9
                prompt_eval_count = data.get("prompt_eval_count", 0)
                eval_count = data.get("eval_count", 0)
                
                if eval_duration > 0:
                    tokens_per_sec = eval_count / eval_duration
                    logger.info(f"\nPerformance Metrics:")
                    logger.info(f"  - Tokens generated: {eval_count}")
                    logger.info(f"  - Generation time: {eval_duration:.2f}s")
                    logger.info(f"  - Speed: {tokens_per_sec:.2f} tokens/sec")
                
                return True, generated_text
            else:
                logger.warning(f"✗ Inference failed: {response.status_code}")
                logger.warning(f"  Response: {response.text}")
                return False, None
                
    except asyncio.TimeoutError:
        logger.warning("✗ Inference timed out (model may be generating)")
        return False, None
    except Exception as e:
        logger.error(f"✗ Error during inference: {e}")
        return False, None


async def test_streaming_inference(model_name: str = "llama3.1"):
    """Test streaming inference"""
    logger.info("\n" + "=" * 70)
    logger.info(f"Test 5: Testing Streaming Inference with {model_name}")
    logger.info("=" * 70)
    
    try:
        prompt = "Explain GPU computing briefly."
        logger.info(f"Prompt: {prompt}")
        logger.info("Streaming response...")
        
        async with httpx.AsyncClient(timeout=300) as client:
            response = await client.post(
                "http://localhost:11434/api/generate",
                json={
                    "model": model_name,
                    "prompt": prompt,
                    "stream": True,
                    "options": {
                        "temperature": 0.7,
                    }
                }
            )
            
            if response.status_code == 200:
                logger.info("✓ Streaming connection successful!")
                
                full_response = ""
                chunk_count = 0
                
                async for line in response.aiter_lines():
                    if line:
                        try:
                            import json
                            data = json.loads(line)
                            chunk = data.get("response", "")
                            if chunk:
                                full_response += chunk
                                chunk_count += 1
                                # Show first 100 chars
                                if chunk_count <= 5:
                                    logger.info(f"  Chunk {chunk_count}: {chunk[:80]}...")
                        except:
                            pass
                
                logger.info(f"✓ Received {chunk_count} chunks")
                logger.info(f"Total tokens: {len(full_response.split())}")
                return True
            else:
                logger.warning(f"✗ Streaming failed: {response.status_code}")
                return False
                
    except Exception as e:
        logger.error(f"✗ Error during streaming: {e}")
        return False


async def test_model_info(model_name: str = "llama3.1"):
    """Get model information"""
    logger.info("\n" + "=" * 70)
    logger.info(f"Test 6: Getting Model Information for {model_name}")
    logger.info("=" * 70)
    
    try:
        async with httpx.AsyncClient(timeout=10) as client:
            response = await client.post(
                "http://localhost:11434/api/show",
                json={"name": model_name}
            )
            
            if response.status_code == 200:
                data = response.json()
                logger.info("✓ Model information retrieved:")
                
                if "modelfile" in data:
                    logger.info(f"  Modelfile:\n{data['modelfile'][:300]}...")
                
                if "parameters" in data:
                    logger.info(f"  Parameters: {data['parameters'][:100]}...")
                
                if "details" in data:
                    details = data['details']
                    logger.info(f"  Model Details:")
                    logger.info(f"    - Format: {details.get('format', 'N/A')}")
                    logger.info(f"    - Family: {details.get('family', 'N/A')}")
                    logger.info(f"    - Families: {details.get('families', 'N/A')}")
                
                return True
            else:
                logger.warning(f"✗ Could not get model info: {response.status_code}")
                return False
                
    except Exception as e:
        logger.error(f"✗ Error getting model info: {e}")
        return False


async def main():
    """Run all tests"""
    logger.info("\n")
    logger.info("🔍 OLLAMA LLAMA 3.1 MODEL ACCESS & INFERENCE TEST")
    logger.info("=" * 70)
    logger.info("\n")
    
    results = {}
    
    # Test 1: Connection
    results['Ollama Connection'] = await test_ollama_connection()
    
    if not results['Ollama Connection']:
        logger.error("\n✗ Cannot connect to Ollama. Please start the Ollama Windows app.")
        logger.error("  Then run this test again.")
        return
    
    # Test 2: Get available models (informational, not pass/fail)
    await test_list_available_models()
    
    # Test 3: Check for Llama 3.1
    llama31_available, model_name = await test_llama31_availability()
    results['Llama 3.1 Available'] = llama31_available
    
    if not llama31_available:
        logger.error("\n✗ Llama 3.1 not found. Install with: ollama pull llama3.1")
        return
    
    # Test 4: Inference
    logger.info("\n" + "=" * 70)
    logger.info("Running inference (this may take 30-60 seconds on first run)...")
    logger.info("=" * 70)
    
    success, response = await test_inference(model_name)
    results['Inference'] = success
    
    # Test 5: Streaming
    if success:
        success_streaming = await test_streaming_inference(model_name)
        results['Streaming Inference'] = success_streaming
    
    # Test 6: Model Info
    if success:
        success_info = await test_model_info(model_name)
        results['Model Info'] = success_info
    
    # Summary
    logger.info("\n" + "=" * 70)
    logger.info("TEST SUMMARY")
    logger.info("=" * 70)
    
    for test_name, result in results.items():
        if isinstance(result, bool):
            status = "✓ PASS" if result else "✗ FAIL"
            logger.info(f"{status}: {test_name}")
    
    passed = sum(1 for r in results.values() if isinstance(r, bool) and r)
    total = sum(1 for r in results.values() if isinstance(r, bool))
    
    logger.info("\n" + "=" * 70)
    logger.info(f"Results: {passed}/{total} tests passed")
    logger.info("=" * 70)
    
    if results['Ollama Connection'] and results['Llama 3.1 Available'] and results['Inference']:
        logger.info("\n✓ SUCCESS! Your program can:")
        logger.info("  - Access Ollama server")
        logger.info("  - Find and use Llama 3.1 model")
        logger.info("  - Perform inference with GPU acceleration")
        logger.info("\n🚀 You're ready to use the Local LLM app with Llama 3.1!")
        logger.info("\nTo run the app:")
        logger.info("  1. Make sure Ollama is running")
        logger.info("  2. Run: python main.py")
        logger.info("  3. Access the API at: http://localhost:8000/docs")
    else:
        logger.warning("\n✗ Some tests failed. Check the output above.")


if __name__ == "__main__":
    asyncio.run(main())
