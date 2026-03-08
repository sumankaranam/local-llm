@echo off
REM Local LLM Web UI - Quick Launch Script
REM This script helps you launch the web UI in your default browser

echo.
echo ╔════════════════════════════════════════════════════════════════╗
echo ║     LOCAL LLM INFERENCE - WEB UI QUICK LAUNCHER               ║
echo ╚════════════════════════════════════════════════════════════════╝
echo.

REM Check if index.html exists
if not exist "index.html" (
    echo ✗ ERROR: index.html not found!
    echo Please make sure you're in the correct directory.
    pause
    exit /b 1
)

echo ✓ Found index.html
echo.
echo Starting the web UI...
echo.

REM Option 1: Direct open with default browser
echo Opening in your default browser...
start "" index.html

echo.
echo ✓ Web UI opened!
echo.
echo ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
echo.
echo Make sure the following are running:
echo.
echo 1. FastAPI Server:
echo    Terminal 1: python main.py
echo.
echo 2. Ollama:
echo    Start the Ollama app (Windows app)
echo.
echo 3. Web UI:
echo    This should now be open in your browser
echo.
echo ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
echo.
echo Features:
echo ✓ Text Generation
echo ✓ Code Analysis
echo ✓ Text Summarization
echo ✓ Real-time GPU Stats
echo ✓ API Health Monitoring
echo.
echo ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
echo.
echo Tips:
echo • Check the status indicator (should be green if API is running)
echo • GPU stats update every 2 seconds
echo • Start with simple prompts
echo • Adjust temperature for different output styles
echo.
echo For more info, see: WEB_UI_README.md
echo.
pause
