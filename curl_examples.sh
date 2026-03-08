#!/bin/bash
# Local LLM Inference API - cURL Examples
# Use these commands to test the API from the terminal

# Make sure the API is running first:
# python main.py

echo "Local LLM Inference API - cURL Examples"
echo "======================================="
echo ""
echo "Prerequisites:"
echo "- Start Ollama: ollama serve"
echo "- Start API: python main.py"
echo "- API runs at: http://localhost:8000"
echo ""
echo "======================================="
echo ""

# ============================================================================
# EXAMPLE 1: Simple Text Generation
# ============================================================================

echo "1. SIMPLE TEXT GENERATION"
echo "------------------------"
echo "Command:"
echo 'curl -X POST "http://localhost:8000/generate" \'
echo '  -H "Content-Type: application/json" \'
echo '  -d '"'"'{
echo '    "prompt": "What is artificial intelligence?",
echo '    "max_tokens": 100,
echo '    "temperature": 0.7
echo '  }'"'"''
echo ""
echo "Running..."
curl -X POST "http://localhost:8000/generate" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "What is artificial intelligence?",
    "max_tokens": 100,
    "temperature": 0.7
  }' | jq .

echo ""
echo ""

# ============================================================================
# EXAMPLE 2: Health Check
# ============================================================================

echo "2. HEALTH CHECK"
echo "---------------"
echo "Command:"
echo 'curl -X GET "http://localhost:8000/health"'
echo ""
echo "Running..."
curl -X GET "http://localhost:8000/health" | jq .

echo ""
echo ""

# ============================================================================
# EXAMPLE 3: List Models
# ============================================================================

echo "3. LIST AVAILABLE MODELS"
echo "------------------------"
echo "Command:"
echo 'curl -X GET "http://localhost:8000/models"'
echo ""
echo "Running..."
curl -X GET "http://localhost:8000/models" | jq .

echo ""
echo ""

# ============================================================================
# EXAMPLE 4: Code Analysis
# ============================================================================

echo "4. CODE ANALYSIS"
echo "----------------"
echo "Command:"
echo 'curl -X POST "http://localhost:8000/analyze" \'
echo '  -H "Content-Type: application/json" \'
echo '  -d '"'"'{ ... }'"'"''
echo ""
echo "Running..."
curl -X POST "http://localhost:8000/analyze" \
  -H "Content-Type: application/json" \
  -d '{
    "code": "def add(a, b):\n    return a + b",
    "question": "What does this function do?",
    "language": "python"
  }' | jq .

echo ""
echo ""

# ============================================================================
# EXAMPLE 5: Text Summarization
# ============================================================================

echo "5. TEXT SUMMARIZATION"
echo "---------------------"
echo "Command:"
echo 'curl -X POST "http://localhost:8000/summarize" \'
echo '  -H "Content-Type: application/json" \'
echo '  -d '"'"'{ ... }'"'"''
echo ""
echo "Running..."
curl -X POST "http://localhost:8000/summarize" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Machine learning is a subset of artificial intelligence that enables systems to learn and improve from experience without being explicitly programmed. It focuses on the development of algorithms and statistical models that computers use to analyze patterns in data.",
    "max_length": 100,
    "style": "concise"
  }' | jq .

echo ""
echo ""

# ============================================================================
# ADDITIONAL NOTES
# ============================================================================

echo "6. ADDITIONAL USEFUL COMMANDS"
echo "-----------------------------"
echo ""
echo "A. Get model info:"
echo 'curl -X GET "http://localhost:8000/model-info" | jq'
echo ""
echo "B. Generate with streaming (requires streaming support):"
echo 'curl -X POST "http://localhost:8000/generate-stream" \'
echo '  -H "Content-Type: application/json" \'
echo '  -d '"'"'{"prompt":"...", "max_tokens":100}'"'"' \'
echo '  -N'
echo ""
echo "C. Pretty print JSON output:"
echo 'curl ... | jq'
echo ""
echo "D. Save response to file:"
echo 'curl ... > response.json'
echo ""
echo "E. Get response headers:"
echo 'curl -i -X POST "http://localhost:8000/generate" ...'
echo ""
echo "======================================="
echo "For more examples, see:"
echo "  - example_usage.py"
echo "  - real_world_examples.py"
echo "  - HOW_TO_USE.md"
echo "======================================="
