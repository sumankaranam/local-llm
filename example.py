"""
Quick start example for Local LLM Inference Service
Run this after starting the service: python main.py
"""

import asyncio
from client import LocalLLMClient


async def main():
    """Run example demonstrations"""
    
    # Initialize client
    client = LocalLLMClient(base_url="http://localhost:8000")
    
    print("=" * 60)
    print("Local LLM Inference Service - Quick Start Example")
    print("=" * 60)
    
    try:
        # 1. Check health
        print("\\n[1] Checking service health...")
        health = client.health_check()
        print(f"    Status: {health['status']}")
        print(f"    Model: {health['model']}")
        print(f"    Context: {health['context_length']} tokens")
        
        # 2. List available models
        print("\\n[2] Available models:")
        try:
            models = client.get_models()
            for model in models.get("models", [])[:5]:
                print(f"    - {model}")
        except:
            print("    (Models endpoint not available)")
        
        # 3. Generate text - Basic prompt
        print("\\n[3] Generating Python function code...")
        result = client.generate(
            prompt="def fibonacci(n):",
            max_tokens=150,
            temperature=0.7,
        )
        print(f"    Generated {result['tokens_generated']} tokens in {result['inference_time_ms']:.2f}ms")
        print(f"    Code:\\n    {result['generated_text']}")
        
        # 4. Analyze code
        print("\\n[4] Analyzing code...")
        code_sample = """def reverse_string(s):
    return s[::-1]"""
        
        analysis = client.analyze_code(
            code=code_sample,
            question="What does this function do and what is its time complexity?",
            language="python",
        )
        print(f"    Analysis: {analysis['analysis'][:200]}...")
        
        # 5. Summarize text
        print("\\n[5] Summarizing text...")
        long_text = """
        Machine learning is a subset of artificial intelligence that enables 
        systems to learn and improve from experience without being explicitly programmed. 
        ML algorithms use historical data as input to predict new output values. 
        The field has rapidly grown and now powers many services we use daily, 
        from recommendation systems to autonomous vehicles.
        """
        
        summary = client.summarize(
            text=long_text,
            max_length=100,
            style="concise",
        )
        print(f"    Original: {summary['original_length']} characters")
        print(f"    Summary: {summary['summary_length']} characters")
        print(f"    Compression: {summary['compression_ratio']:.1%}")
        print(f"    Summary: {summary['summary']}")
        
        # 6. Use for coding tasks
        print("\\n[6] Help with coding task...")
        coding_prompt = """
        Write a Python function that:
        1. Takes a list of integers as input
        2. Returns the sum of even numbers
        3. Includes error handling
        
        def sum_even_numbers(numbers):
        """
        
        result = client.generate(
            prompt=coding_prompt.strip(),
            max_tokens=200,
            temperature=0.5,  # Lower temp for more deterministic code
        )
        print(f"    Generated function:\\n{result['generated_text']}")
        
        print("\\n" + "=" * 60)
        print("Examples completed successfully!")
        print("=" * 60)
        
    except ConnectionError:
        print("\\n✗ Error: Cannot connect to service at http://localhost:8000")
        print("  Make sure to start the service first: python main.py")
    except Exception as e:
        print(f"\\n✗ Error: {e}")
    
    finally:
        client.close()


if __name__ == "__main__":
    print("\\nMake sure the service is running:")
    print("  1. Terminal 1: ollama serve")
    print("  2. Terminal 2: python main.py")
    print("\\nThen run this script...")
    print()
    
    asyncio.run(main()) if hasattr(asyncio, 'run') else None or asyncio.get_event_loop().run_until_complete(main())
