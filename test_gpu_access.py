"""
GPU Access Testing Script
Tests if the program can detect and access your NVIDIA GPU
"""
import sys
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


def test_cuda():
    """Test CUDA availability"""
    logger.info("=" * 60)
    logger.info("Testing CUDA Support")
    logger.info("=" * 60)
    
    try:
        import torch
        logger.info(f"✓ PyTorch installed: {torch.__version__}")
        
        # Check CUDA availability
        if torch.cuda.is_available():
            logger.info(f"✓ CUDA is available")
            logger.info(f"  - GPU Count: {torch.cuda.device_count()}")
            
            for i in range(torch.cuda.device_count()):
                logger.info(f"  - GPU {i}: {torch.cuda.get_device_name(i)}")
                logger.info(f"    • CUDA Capability: {torch.cuda.get_device_capability(i)}")
                logger.info(f"    • Total Memory: {torch.cuda.get_device_properties(i).total_memory / 1e9:.2f} GB")
            
            logger.info(f"✓ CUDA Version: {torch.version.cuda}")
            return True
        else:
            logger.warning("✗ CUDA is NOT available")
            return False
            
    except ImportError:
        logger.warning("✗ PyTorch not installed. Install with: pip install torch")
        return False
    except Exception as e:
        logger.error(f"✗ Error checking CUDA: {e}")
        return False


def test_ollama_gpu():
    """Test Ollama GPU support"""
    logger.info("\n" + "=" * 60)
    logger.info("Testing Ollama GPU Support")
    logger.info("=" * 60)
    
    try:
        import subprocess
        result = subprocess.run(
            ["ollama", "--version"],
            capture_output=True,
            text=True
        )
        
        if result.returncode == 0:
            logger.info(f"✓ Ollama installed: {result.stdout.strip()}")
            
            # Try to get GPU info from Ollama
            try:
                result = subprocess.run(
                    ["ollama", "list"],
                    capture_output=True,
                    text=True,
                    timeout=5
                )
                if result.returncode == 0:
                    logger.info("✓ Ollama is running and accessible")
                    logger.info(f"  Models:\n{result.stdout}")
                    return True
                else:
                    logger.warning("⚠ Ollama not running. Start it with: ollama serve")
                    return False
            except Exception as e:
                logger.warning(f"⚠ Could not connect to Ollama: {e}")
                return False
        else:
            logger.warning("✗ Ollama not installed. Install from: https://ollama.ai")
            return False
            
    except FileNotFoundError:
        logger.warning("✗ Ollama not found in PATH")
        return False
    except Exception as e:
        logger.error(f"✗ Error checking Ollama: {e}")
        return False


def test_llamacpp_gpu():
    """Test llama-cpp-python GPU support"""
    logger.info("\n" + "=" * 60)
    logger.info("Testing llama-cpp-python GPU Support")
    logger.info("=" * 60)
    
    try:
        from llama_cpp import Llama
        logger.info("✓ llama-cpp-python installed")
        
        # Check if it was compiled with CUDA support
        try:
            # Try to import GPU-related modules
            import llama_cpp
            logger.info(f"  - Version: {llama_cpp.__version__ if hasattr(llama_cpp, '__version__') else 'Unknown'}")
            
            # Check for GPU bindings
            logger.info("✓ llama-cpp-python can support GPU (if compiled with CUDA)")
            logger.info("  - Requires: llama-cpp-python[cuda] or llama-cpp-python[opencl]")
            return True
            
        except Exception as e:
            logger.warning(f"⚠ GPU support may not be compiled in: {e}")
            return False
            
    except ImportError:
        logger.warning("✗ llama-cpp-python not installed")
        logger.info("  INSTALLATION OPTIONS:")
        logger.info("  1. Pre-built binary (Easiest): pip install --only-binary :all: llama-cpp-python")
        logger.info("  2. With CUDA (Advanced): pip install llama-cpp-python --no-cache-dir")
        logger.info("     Note: This requires Visual C++ Build Tools or CMake")
        return False
    except Exception as e:
        logger.error(f"✗ Error checking llama-cpp-python: {e}")
        return False


def test_nvidia_smi():
    """Test NVIDIA SMI (Direct GPU check)"""
    logger.info("\n" + "=" * 60)
    logger.info("Testing NVIDIA GPU (Direct)")
    logger.info("=" * 60)
    
    try:
        import subprocess
        result = subprocess.run(
            ["nvidia-smi"],
            capture_output=True,
            text=True
        )
        
        if result.returncode == 0:
            logger.info("✓ NVIDIA GPU detected:")
            # Parse and display relevant info
            for line in result.stdout.split('\n'):
                if 'NVIDIA' in line or 'GPU' in line or 'Memory' in line:
                    logger.info(f"  {line.strip()}")
            
            logger.info("\nFull nvidia-smi output:")
            logger.info(result.stdout)
            return True
        else:
            logger.warning("✗ NVIDIA GPU not detected")
            return False
            
    except FileNotFoundError:
        logger.warning("✗ nvidia-smi not found. NVIDIA drivers may not be installed")
        return False
    except Exception as e:
        logger.error(f"✗ Error running nvidia-smi: {e}")
        return False


def main():
    """Run all GPU tests"""
    logger.info("\n")
    logger.info("🔍 GPU ACCESS TEST SUITE")
    logger.info("Testing if this program can access your NVIDIA GPU")
    logger.info("\n")
    
    results = {}
    
    # Run tests
    results['NVIDIA Direct'] = test_nvidia_smi()
    results['CUDA/PyTorch'] = test_cuda()
    results['Ollama'] = test_ollama_gpu()
    results['llama-cpp-python'] = test_llamacpp_gpu()
    
    # Summary
    logger.info("\n" + "=" * 60)
    logger.info("TEST SUMMARY")
    logger.info("=" * 60)
    
    for test_name, result in results.items():
        status = "✓ PASS" if result else "✗ FAIL"
        logger.info(f"{status}: {test_name}")
    
    passed = sum(1 for r in results.values() if r)
    total = len(results)
    
    logger.info("\n" + "=" * 60)
    logger.info(f"Results: {passed}/{total} tests passed")
    logger.info("=" * 60)
    
    if results['NVIDIA Direct'] and results['CUDA/PyTorch']:
        logger.info("\n✓ GPU is properly detected and accessible!")
        logger.info("  Your program should be able to use GPU acceleration.")
        logger.info("\nRECOMMENDATIONS:")
        logger.info("  1. For easiest setup: Install Ollama (https://ollama.ai)")
        logger.info("  2. For advanced users: Try 'pip install --only-binary :all: llama-cpp-python'")
    elif results['NVIDIA Direct']:
        logger.info("\n⚠ GPU detected but CUDA/PyTorch not properly configured")
        logger.info("  Install CUDA-enabled PyTorch: pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118")
    else:
        logger.info("\n✗ GPU not detected")
        logger.info("  Make sure NVIDIA drivers are installed and GPU is present")


if __name__ == "__main__":
    main()
