# Web UI - Local LLM Inference

A beautiful, single-page web application for interacting with your local LLM inference API with GPU statistics monitoring.

## Features

✨ **Key Features:**
- 🎯 Text Generation with adjustable parameters
- 💻 Code Analysis and explanations
- 📝 Text Summarization
- 📊 Real-time GPU Statistics
  - GPU Utilization %
  - Memory Usage (MB)
  - Temperature (°C)
  - Power Consumption (W)
- 🔄 Auto-refreshing stats every 2 seconds
- ⚡ API health status monitoring
- 📱 Responsive design for all screen sizes
- ⌨️ Multiple inference modes (Generate, Analyze, Summarize)

## Quick Start

### 1. Start the API Server
Make sure the FastAPI server is running:

```bash
python main.py
```

### 2. Open the Web UI
Simply open `index.html` in your web browser:

**Option A: Direct open**
- Double-click `index.html` file
- Or right-click → Open with → Your preferred browser

**Option B: Using a simple HTTP server**
```bash
# Python 3
python -m http.server 8080

# Then open: http://localhost:8080
```

**Option C: VS Code Live Server**
- Install "Live Server" extension
- Right-click `index.html` → "Open with Live Server"

### 3. Start Using!
The web app will automatically:
- Connect to your API (http://localhost:8000)
- Display GPU stats
- Show connection status

## How to Use

### Text Generation
1. Enter a prompt (e.g., "What is AI?")
2. Adjust **Max Tokens** (output length) with the slider
3. Adjust **Temperature** (creativity) with the slider
   - 0.3-0.5: Focused, factual
   - 0.7: Balanced
   - 0.9+: Creative, random
4. Click **Generate**
5. View the response with inference statistics

### Code Analysis
1. Click the **"Analyze Code"** tab
2. Paste your code
3. Enter a question (e.g., "What does this do?")
4. Select the programming language
5. Click **Analyze**
6. Get AI-powered code insights

### Text Summarization
1. Click the **"Summarize"** tab
2. Paste your text
3. Adjust **Max Length** for summary size
4. Choose summary style (Concise or Detailed)
5. Click **Summarize**
6. Get a condensed version

### GPU Statistics
- **GPU Utilization**: Real-time GPU compute usage (%)
- **GPU Memory**: VRAM used vs total (MB)
- **Temperature**: GPU thermal status (°C)
- **Power Usage**: Current power draw (W)
- Click **Refresh** button for immediate update
- Stats auto-refresh every 2 seconds

### Connection Status
The status indicator shows:
- 🟢 **Green dot + "Connected"**: API is running and healthy
- 🔴 **Red dot + "Disconnected"**: API is offline

## System Requirements

✅ **What you have:**
- GPU: NVIDIA RTX 4050 (6GB VRAM)
- Model: Llama 3.1 (4.58 GB)
- API: FastAPI at localhost:8000
- Speed: ~26 tokens/second

✅ **What you need:**
- Modern web browser (Chrome, Firefox, Edge, Safari)
- API server running (`python main.py`)
- Ollama running with Llama 3.1 model

## File Information

- **`index.html`**: The complete web application (single file)
- No additional server needed
- No build process required
- Pure HTML + CSS + JavaScript

## Troubleshooting

### "Cannot connect to API"
**Issue:** Red status indicator, connection error
**Solution:**
1. Make sure `python main.py` is running
2. Make sure Ollama is running with the model
3. Check that the API is on `http://localhost:8000`
4. Try refreshing the page

### GPU stats showing wrong values
**Issue:** GPU stats not updating or showing 0
**Solution:**
1. Make sure NVIDIA drivers are installed
2. Try clicking the "Refresh" button
3. Run `nvidia-smi` in terminal to verify GPU
4. Check that the API server is running

### Slow responses
**Issue:** Inference is taking too long
**Solution:**
1. Check GPU stats - if GPU util is high, GPU is working
2. Reduce **Max Tokens** for faster responses
3. Use **Temperature** 0.3-0.5 for faster generation
4. Close other GPU-intensive applications

### API shows as offline
**Issue:** Status shows "Disconnected"
**Solution:**
1. Check if `python main.py` is running
2. Check if Ollama app is running
3. Look at the terminal for error messages
4. Try `curl http://localhost:8000/health` in terminal

## API Endpoints Used

The web app communicates with these endpoints:

- `GET /health` - Check API status
- `POST /generate` - Text generation
- `POST /analyze` - Code analysis  
- `POST /summarize` - Text summarization
- `GET /gpu-stats` - GPU statistics

## Tips for Best Results

**For Technical Content** (0.3-0.5 temperature):
- Code explanation
- Technical documentation
- Questions with factual answers
- Academic content

**For Creative Content** (0.7-0.9 temperature):
- Story writing
- Creative prompts
- General conversation
- Brainstorming

**For Code Analysis** (auto 0.3):
- Always uses low temperature for accuracy
- Good for bug finding
- Great for optimization suggestions
- Helpful for learning

**For Summarization** (auto 0.5):
- Works well with any text
- Concise style is shorter
- Detailed style preserves nuance

## Performance Notes

- **First request**: May take 2-3 seconds (model loading)
- **Subsequent requests**: ~38ms per token
- **Speed**: ~26 tokens/second on your RTX 4050
- **Memory**: Model uses ~4.6 GB VRAM
- **Max tokens**: Limit to 500 for best performance

## Browser Compatibility

✅ **Fully supported:**
- Chrome 90+
- Firefox 88+
- Edge 90+
- Safari 14+

✅ **Features used:**
- Fetch API
- CSS Grid & Flexbox
- ES6 JavaScript
- Local Storage (not used)

## Advanced Usage

### Custom Prompts
You can create and save custom prompts by modifying the placeholder text in the code.

### Integration
This web app can be served from:
- Any web server (Apache, Nginx, etc.)
- S3 bucket
- GitHub Pages
- Local file system

## Support

If you encounter issues:

1. **Check the browser console** (F12 → Console tab)
2. **Check the API logs** (watch `python main.py` output)
3. **Verify GPU** with `nvidia-smi`
4. **Test API directly** with `test_ollama_llama31.py`

## Example Use Cases

### 📚 Learning
- Ask questions about topics
- Get code explanations
- Understand algorithms

### 💼 Productivity
- Summarize documents
- Generate content outlines
- Analyze code quality

### 🎓 Development
- Code review and suggestions
- Bug analysis
- Optimization tips

### ✍️ Writing
- Brainstorming ideas
- Grammar checking (via analysis)
- Content generation

## Next Steps

1. ✅ Open `index.html` in your browser
2. ✅ Check that API connects (green status)
3. ✅ Watch GPU stats update
4. ✅ Try a simple prompt first
5. ✅ Experiment with different settings

**Enjoy your local LLM inference! 🚀**
