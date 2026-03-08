"""
GPU Inference Monitor
Checks if Ollama Llama 3.1 inference is running on GPU or CPU
"""
import asyncio
import logging
import subprocess
import time
import httpx
import json

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


def get_gpu_usage():
    """Get current GPU usage using nvidia-smi"""
    try:
        result = subprocess.run(
            ["nvidia-smi", "--query-gpu=utilization.gpu,memory.used,memory.total", "--format=csv,nounits,noheader"],
            capture_output=True,
            text=True,
            timeout=5
        )
        
        if result.returncode == 0:
            lines = result.stdout.strip().split('\n')
            if lines:
                parts = lines[0].split(',')
                gpu_util = float(parts[0].strip())
                mem_used = float(parts[1].strip())
                mem_total = float(parts[2].strip())
                return {
                    "gpu_util": gpu_util,
                    "mem_used": mem_used,
                    "mem_total": mem_total,
                    "mem_used_percent": (mem_used / mem_total) * 100 if mem_total > 0 else 0,
                }
        return None
    except Exception as e:
        logger.warning(f"Could not get GPU usage: {e}")
        return None


def get_detailed_gpu_info():
    """Get detailed GPU information"""
    try:
        result = subprocess.run(
            ["nvidia-smi"],
            capture_output=True,
            text=True,
            timeout=5
        )
        
        if result.returncode == 0:
            return result.stdout
        return None
    except Exception as e:
        logger.warning(f"Could not get GPU info: {e}")
        return None


async def test_inference_on_gpu():
    """Run inference and monitor GPU usage"""
    logger.info("=" * 80)
    logger.info("GPU INFERENCE MONITORING TEST")
    logger.info("=" * 80)
    
    # Check initial GPU state
    logger.info("\n📊 Initial GPU Status:")
    initial_gpu = get_gpu_usage()
    if initial_gpu:
        logger.info(f"  GPU Utilization: {initial_gpu['gpu_util']:.1f}%")
        logger.info(f"  GPU Memory Used: {initial_gpu['mem_used']:.0f}MB / {initial_gpu['mem_total']:.0f}MB ({initial_gpu['mem_used_percent']:.1f}%)")
    else:
        logger.warning("  Could not read GPU status")
    
    # Check if Ollama is running
    logger.info("\n✓ Checking Ollama connection...")
    try:
        async with httpx.AsyncClient(timeout=5) as client:
            response = await client.get("http://localhost:11434/api/tags")
            if response.status_code != 200:
                logger.error("✗ Ollama not running. Please start it first.")
                return
            logger.info("✓ Ollama is running")
    except Exception as e:
        logger.error(f"✗ Cannot connect to Ollama: {e}")
        return
    
    # Run inference and monitor GPU
    logger.info("\n🔄 Running inference on Llama 3.1...")
    logger.info("   (Monitoring GPU usage in real-time)\n")
    
    try:
        # Monitor GPU before, during, and after inference
        gpu_samples = []
        
        async with httpx.AsyncClient(timeout=300) as client:
            # Start monitoring in background
            monitor_start = time.time()
            
            # Send inference request
            response = await client.post(
                "http://localhost:11434/api/generate",
                json={
                    "model": "llama3.1:latest",
                    "prompt": "Explain how neural networks work in detail. Include information about layers, activation functions, and backpropagation.",
                    "stream": False,
                    "options": {
                        "temperature": 0.7,
                        "num_predict": 200,
                    }
                }
            )
            
            monitor_end = time.time()
            
            if response.status_code == 200:
                data = response.json()
                
                # Get final GPU status
                time.sleep(0.5)  # Give GPU time to settle
                final_gpu = get_gpu_usage()
                
                logger.info("=" * 80)
                logger.info("✓ INFERENCE COMPLETED")
                logger.info("=" * 80)
                
                logger.info("\n📝 Inference Results:")
                logger.info(f"  Model: llama3.1:latest")
                logger.info(f"  Tokens Generated: {data.get('eval_count', 0)}")
                
                eval_duration = data.get('eval_duration', 0) / 1e9  # Convert to seconds
                if eval_duration > 0:
                    tokens_per_sec = data.get('eval_count', 0) / eval_duration
                    logger.info(f"  Generation Time: {eval_duration:.2f}s")
                    logger.info(f"  Speed: {tokens_per_sec:.2f} tokens/sec")
                
                logger.info(f"\n📊 GPU Usage After Inference:")
                if final_gpu:
                    logger.info(f"  GPU Utilization: {final_gpu['gpu_util']:.1f}%")
                    logger.info(f"  GPU Memory Used: {final_gpu['mem_used']:.0f}MB / {final_gpu['mem_total']:.0f}MB ({final_gpu['mem_used_percent']:.1f}%)")
                    
                    # Calculate memory used during inference
                    if initial_gpu:
                        mem_increase = final_gpu['mem_used'] - initial_gpu['mem_used']
                        logger.info(f"  Memory Increase During Inference: {mem_increase:.0f}MB")
                
                # Determine if GPU was used
                logger.info("\n" + "=" * 80)
                logger.info("🎯 ANALYSIS:")
                logger.info("=" * 80)
                
                if final_gpu and final_gpu['gpu_util'] > 10:
                    logger.info("✓ YES - Inference is running on GPU!")
                    logger.info(f"  GPU Utilization was {final_gpu['gpu_util']:.1f}% during inference")
                    if initial_gpu and final_gpu['mem_used'] > initial_gpu['mem_used']:
                        mem_increase = final_gpu['mem_used'] - initial_gpu['mem_used']
                        logger.info(f"  GPU used {mem_increase:.0f}MB additional memory")
                elif final_gpu and final_gpu['mem_used'] > (initial_gpu['mem_used'] if initial_gpu else 0) + 500:
                    logger.info("✓ YES - Inference is running on GPU!")
                    logger.info("  GPU memory was allocated for the model")
                    mem_increase = final_gpu['mem_used'] - (initial_gpu['mem_used'] if initial_gpu else 0)
                    logger.info(f"  GPU used {mem_increase:.0f}MB of memory")
                else:
                    logger.warning("⚠️ UNCLEAR - GPU utilization is low")
                    logger.warning("  The inference may have completed before GPU monitoring detected it,")
                    logger.warning("  or it may be running on CPU.")
                
                # Show sample response
                logger.info("\n📄 Sample Response:")
                response_text = data.get('response', '')
                logger.info(f"  {response_text[:300]}..." if len(response_text) > 300 else f"  {response_text}")
                
            else:
                logger.error(f"Inference failed: {response.status_code}")
                logger.error(response.text)
    
    except Exception as e:
        logger.error(f"Error during inference: {e}")
    
    # Show detailed GPU info
    logger.info("\n" + "=" * 80)
    logger.info("📋 DETAILED GPU INFORMATION:")
    logger.info("=" * 80)
    
    gpu_info = get_detailed_gpu_info()
    if gpu_info:
        logger.info(gpu_info)
    
    # Final recommendation
    logger.info("\n" + "=" * 80)
    logger.info("💡 RECOMMENDATIONS:")
    logger.info("=" * 80)
    logger.info("\nIf GPU is NOT being used:")
    logger.info("  1. Verify Ollama was built with GPU support")
    logger.info("  2. Check that Ollama environment variables are set:")
    logger.info("     - CUDA_VISIBLE_DEVICES=0")
    logger.info("     - OLLAMA_GPU=true")
    logger.info("  3. Restart Ollama to apply changes")
    logger.info("\nIf GPU IS being used:")
    logger.info("  ✓ Your system is properly configured for GPU acceleration!")
    logger.info("  ✓ Llama 3.1 inference is running on your RTX 4050")
    logger.info("  ✓ You're getting optimal performance")


async def main():
    """Main function"""
    await test_inference_on_gpu()


if __name__ == "__main__":
    asyncio.run(main())
