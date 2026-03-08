"""
QUICK EXAMPLE: How to Use Local LLM Inference API
Run this file to see working examples
"""

import requests
import json
import time

# API endpoint
API_URL = "http://localhost:8000"

def print_section(title):
    """Print a formatted section header"""
    print("\n" + "="*70)
    print(f"  {title}")
    print("="*70)

# ============================================================================
# EXAMPLE 1: Simple Generation
# ============================================================================

def example_1_simple_generation():
    """Most basic example - generate text from a prompt"""
    print_section("EXAMPLE 1: Simple Text Generation")
    
    url = f"{API_URL}/generate"
    
    payload = {
        "prompt": "What is machine learning? Explain briefly.",
        "max_tokens": 100,
        "temperature": 0.7
    }
    
    print(f"\nPrompt: {payload['prompt']}")
    print("\nSending request...")
    
    try:
        response = requests.post(url, json=payload, timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            print(f"\n✓ Response received in {result['inference_time_ms']}ms")
            print(f"\nGenerated Text:\n{result['generated_text']}")
        else:
            print(f"✗ Error: {response.status_code}")
    
    except requests.exceptions.ConnectionError:
        print("✗ Cannot connect to server!")
        print("  Make sure to run: python main.py")
    except Exception as e:
        print(f"✗ Error: {e}")


# ============================================================================
# EXAMPLE 2: Code Analysis
# ============================================================================

def example_2_code_analysis():
    """Analyze code using the LLM"""
    print_section("EXAMPLE 2: Code Analysis")
    
    url = f"{API_URL}/analyze"
    
    code = """
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)
"""
    
    payload = {
        "code": code,
        "question": "What does this function do and is it efficient?",
        "language": "python"
    }
    
    print(f"\nCode:\n{code}")
    print(f"Question: {payload['question']}")
    print("\nAnalyzing...")
    
    try:
        response = requests.post(url, json=payload, timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            print(f"\n✓ Analysis completed in {result['inference_time_ms']}ms")
            print(f"\nAnalysis:\n{result['analysis']}")
        else:
            print(f"✗ Error: {response.status_code}")
    
    except Exception as e:
        print(f"✗ Error: {e}")


# ============================================================================
# EXAMPLE 3: Text Summarization
# ============================================================================

def example_3_summarization():
    """Summarize text"""
    print_section("EXAMPLE 3: Text Summarization")
    
    url = f"{API_URL}/summarize"
    
    text = """
    Artificial Intelligence (AI) is transforming industries across the globe. 
    Machine learning, a subset of AI, enables computers to learn from data without 
    being explicitly programmed. Deep learning, which uses neural networks with 
    multiple layers, has achieved remarkable results in image recognition, natural 
    language processing, and game playing. GPU acceleration has been crucial in 
    making these computations practical. Today, AI applications range from virtual 
    assistants and recommendation systems to autonomous vehicles and medical diagnostics.
    """
    
    payload = {
        "text": text,
        "max_length": 50,
        "style": "concise"
    }
    
    print(f"\nOriginal text length: {len(text)} characters")
    print(f"Summarizing with {payload['style']} style...")
    
    try:
        response = requests.post(url, json=payload, timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            print(f"\n✓ Summarization completed")
            print(f"  Original: {result['original_length']} chars")
            print(f"  Summary: {result['summary_length']} chars")
            print(f"  Compression: {result['compression_ratio']:.1%}")
            print(f"\nSummary:\n{result['summary']}")
        else:
            print(f"✗ Error: {response.status_code}")
    
    except Exception as e:
        print(f"✗ Error: {e}")


# ============================================================================
# EXAMPLE 4: Multiple Prompts (Batch)
# ============================================================================

def example_4_batch_processing():
    """Process multiple prompts"""
    print_section("EXAMPLE 4: Batch Processing")
    
    url = f"{API_URL}/generate"
    
    prompts = [
        "What is Python used for?",
        "Explain neural networks",
        "What is cloud computing?"
    ]
    
    print(f"\nProcessing {len(prompts)} prompts...\n")
    
    try:
        for i, prompt in enumerate(prompts, 1):
            print(f"{i}. {prompt}")
            
            response = requests.post(
                url,
                json={
                    "prompt": prompt,
                    "max_tokens": 50,
                    "temperature": 0.7
                },
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                generated = result['generated_text']
                # Show first 100 characters
                preview = generated[:100] + "..." if len(generated) > 100 else generated
                print(f"   Response: {preview}\n")
            else:
                print(f"   Error: {response.status_code}\n")
    
    except Exception as e:
        print(f"✗ Error: {e}")


# ============================================================================
# EXAMPLE 5: Check API Status
# ============================================================================

def example_5_health_check():
    """Check if API is running and get model info"""
    print_section("EXAMPLE 5: API Status & Model Info")
    
    try:
        # Check health
        print("\nChecking API health...")
        response = requests.get(f"{API_URL}/health", timeout=5)
        
        if response.status_code == 200:
            health = response.json()
            print(f"✓ API Status: HEALTHY")
            print(f"  Model: {health['model']}")
            print(f"  GPU Available: {health['gpu_available']}")
            print(f"  Context Length: {health['context_length']} tokens")
        else:
            print(f"✗ Health check failed: {response.status_code}")
            return
        
        # List models
        print("\nListing available models...")
        response = requests.get(f"{API_URL}/models", timeout=5)
        
        if response.status_code == 200:
            models = response.json()
            print(f"✓ Available models: {models['models']}")
            print(f"  Current model: {models['current_model']}")
        else:
            print(f"✗ Failed to list models: {response.status_code}")
    
    except requests.exceptions.ConnectionError:
        print("✗ Cannot connect to API!")
        print("  Make sure to start the server with: python main.py")
    except Exception as e:
        print(f"✗ Error: {e}")


# ============================================================================
# MAIN
# ============================================================================

def main():
    """Run all examples"""
    
    print("""
╔════════════════════════════════════════════════════════════════════╗
║   LOCAL LLM INFERENCE API - QUICK START EXAMPLES                  ║
╚════════════════════════════════════════════════════════════════════╝

This script demonstrates how to use the Local LLM Inference API.

BEFORE RUNNING:
1. Make sure the API server is running:
   python main.py

2. Make sure Ollama is running with Llama 3.1 model

3. Run this script:
   python example_usage.py
    """)
    
    input("\nPress Enter to start the examples...")
    
    # Run examples
    example_5_health_check()
    
    input("\nPress Enter for Example 1...")
    example_1_simple_generation()
    
    input("\nPress Enter for Example 2...")
    example_2_code_analysis()
    
    input("\nPress Enter for Example 3...")
    example_3_summarization()
    
    input("\nPress Enter for Example 4...")
    example_4_batch_processing()
    
    print_section("Summary")
    print("""
✓ All examples completed!

📚 NEXT STEPS:

1. Try the Interactive API Docs:
   http://localhost:8000/docs

2. Write your own application using the examples

3. Use these endpoints:
   - POST /generate          - Text generation
   - POST /generate-stream   - Streaming text
   - POST /analyze          - Code analysis
   - POST /summarize        - Text summarization
   - GET /health            - Check status
   - GET /models            - List models

4. Tips:
   - Lower temperature (0.3) for technical/factual tasks
   - Higher temperature (0.8) for creative tasks
   - Use streaming for long responses
   - max_tokens: 50-500 recommended

Happy inferencing! 🚀
    """)


if __name__ == "__main__":
    main()
