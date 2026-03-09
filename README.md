# 🤖 Retell AI Chatbot with Groq LLM (FREE)

Audio + Text Chatbot with **FREE Groq LLM** and **Retell AI Voice**

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red)
![Groq LLM](https://img.shields.io/badge/Groq%20LLM-FREE-brightgreen)

---

## 🎯 Features

✅ **Audio + Text Chat** - Voice conversations via Retell AI
✅ **FREE LLM** - Groq (no subscription needed)
✅ **Real-time Responses** - Fast and responsive
✅ **Conversation History** - Persistent memory
✅ **Beautiful UI** - Streamlit frontend
✅ **Production-Ready** - FastAPI backend
✅ **Easy Deployment** - Simple setup

---

## 📋 Project Structure

```
retell-groq-chatbot/
├── backend/
│   ├── main.py              # FastAPI backend with Groq LLM
│   ├── requirements.txt      # Python dependencies
│   └── .env.example         # Environment variables template
├── frontend/
│   ├── app.py              # Streamlit UI
│   └── requirements.txt      # Streamlit dependencies
├── README.md               # This file
└── docker-compose.yml      # Docker setup (optional)
```

---

## 🚀 Quick Start (5 minutes)

### Step 1: Get Free API Keys

1. **Groq API Key** (FREE)
   - Visit: https://console.groq.com
   - Sign up (free account)
   - Generate API key
   - Copy the key

2. **Retell AI API Key** (FREE trial available)
   - Visit: https://retellai.com
   - Sign up (free account)
   - Generate API key
   - Copy the key

### Step 2: Clone & Setup

```bash
# Clone this project
git clone https://github.com/YOUR_USERNAME/retell-groq-chatbot.git
cd retell-groq-chatbot

# Create .env file
cp backend/.env.example backend/.env

# Edit .env and add your API keys
nano backend/.env
# Add:
# GROQ_API_KEY=your_groq_key_here
# RETELL_API_KEY=your_retell_key_here
```

### Step 3: Install Dependencies

```bash
# Backend dependencies
cd backend
pip install -r requirements.txt

# Frontend dependencies (in another terminal)
cd frontend
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
# Terminal 1: Start Backend
cd backend
python main.py
# Backend running at: http://localhost:8000

# Terminal 2: Start Frontend
cd frontend
streamlit run app.py
# Frontend running at: http://localhost:8501
```

### Step 5: Open in Browser

Visit: http://localhost:8501

Start chatting! 🎉

---

## 📚 API Endpoints

### `/chat` (POST)
Send a text message and get AI response

```json
{
  "conversation_id": "conv_12345",
  "message": "What is Groq LLM?"
}
```

Response:
```json
{
  "status": "success",
  "assistant_message": "Groq LLM is a fast and free language model...",
  "turn_count": 1
}
```

### `/retell-webhook` (POST)
Webhook endpoint for Retell AI voice integration

```json
{
  "conversation_id": "conv_12345",
  "transcript": "What time is it?"
}
```

### `/conversation/{conversation_id}` (GET)
Get conversation history

### `/health` (GET)
Health check endpoint

### `/models` (GET)
Get available Groq models

---

## 🎙️ Voice Setup with Retell AI (Optional)

To enable voice conversations:

1. **Create Retell AI Agent**
   - Go to https://retellai.com/dashboard
   - Create new agent
   - Get agent ID
   - Add webhook URL: `http://localhost:8000/retell-webhook`

2. **Configure Agent**
   ```
   Webhook URL: http://localhost:8000/retell-webhook
   Model: Groq (via our backend)
   Voice: ElevenLabs or Retell's default
   ```

3. **Test Voice**
   - Call your agent from Retell dashboard
   - Speak naturally
   - AI responds with voice

---

## 🧠 Available Groq Models (All FREE!)

```
1. Mixtral 8x7B (Default)
   - Fastest
   - Best for real-time
   - Recommended ⭐

2. Llama 2 70B
   - Most powerful
   - Better for complex reasoning
   - Good for long responses

3. Gemma 7B
   - Lightweight
   - Good for edge deployment
   - Fast responses
```

All models are **100% FREE** on Groq!

---

## 🔧 Configuration

### Backend (.env)

```env
# Required
GROQ_API_KEY=gsk_xxxxxxxxxxxxx
RETELL_API_KEY=your_retell_key

# Optional
PORT=8000
HOST=0.0.0.0
RETELL_AGENT_ID=your_agent_id
```

### System Prompt Customization

Edit the `SYSTEM_PROMPT` in `backend/main.py` to customize chatbot behavior:

```python
SYSTEM_PROMPT = """You are a helpful AI assistant...
Be concise, clear, and helpful.
Keep responses under 200 words."""
```

---

## 📦 Docker Deployment (Optional)

### Using Docker Compose

```bash
# Build and run
docker-compose up -d

# Check logs
docker-compose logs -f

# Stop
docker-compose down
```

### Manual Docker

```bash
# Build backend image
docker build -t retell-groq-backend ./backend

# Run backend
docker run -p 8000:8000 \
  -e GROQ_API_KEY=your_key \
  -e RETELL_API_KEY=your_key \
  retell-groq-backend

# Run frontend
docker run -p 8501:8501 \
  -v $(pwd)/frontend:/app \
  -w /app \
  streamlit run app.py
```

---

## 🌐 Deployment Options

### 1. **Local (Development)**
```bash
python backend/main.py &
streamlit run frontend/app.py
```

### 2. **Heroku**
```bash
# Add Procfile
web: gunicorn backend.main:app
```

### 3. **Railway**
```bash
# Add railway.json
{
  "builder": "nixpacks",
  "startCommand": "python backend/main.py && streamlit run frontend/app.py"
}
```

### 4. **Vercel + Backend as Separate Service**
- Deploy backend to Railway/Render
- Deploy frontend to Vercel
- Update backend URL in frontend config

### 5. **AWS**
- Backend: AWS Lambda + API Gateway
- Frontend: S3 + CloudFront
- See AWS setup guide

---

## 📖 Usage Examples

### Text Chat
1. Open http://localhost:8501
2. Type your message
3. Click "Send"
4. AI responds with Groq LLM

### Voice Chat (with Retell AI)
1. Call your Retell AI agent
2. Speak naturally
3. Speech is transcribed
4. Groq LLM generates response
5. Retell AI speaks response

### Programmatic Access
```python
import requests

response = requests.post(
    "http://localhost:8000/chat",
    json={
        "conversation_id": "my_conv",
        "message": "What is AI?"
    }
)

print(response.json()["assistant_message"])
```

---

## 🐛 Troubleshooting

### Backend won't start
```bash
# Check Python version
python --version  # Need 3.8+

# Check dependencies
pip list

# Reinstall requirements
pip install -r requirements.txt --force-reinstall
```

### Frontend can't connect to backend
```bash
# Check backend is running
curl http://localhost:8000/health

# Check backend URL in frontend
# Settings → Backend URL → http://localhost:8000

# Enable CORS in backend (already done)
```

### Groq API errors
```bash
# Verify API key
echo $GROQ_API_KEY

# Check Groq console
# https://console.groq.com/keys
```

### Slow responses
```bash
# Check model
# Switch to Mixtral 8x7B (faster)
# In backend/main.py, line ~90
```

---

## 📊 Performance

| Metric | Value |
|--------|-------|
| LLM Response Time | 2-5s (Groq) |
| Streamlit Load Time | 1-2s |
| Chat History | Unlimited |
| Concurrent Users | Limited by Groq API |
| Cost | $0 (for testing) |

---

## 🔒 Security

- ✅ API keys stored in `.env` (not in code)
- ✅ CORS enabled only for localhost in dev
- ✅ No user data stored permanently
- ✅ Conversation IDs are unique
- ✅ All endpoints validate input

For production:
```python
# Update CORS settings
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com"],
    allow_credentials=True,
    allow_methods=["POST", "GET"],
    allow_headers=["*"],
)
```

---

## 🤝 Contributing

Pull requests welcome! Please:
1. Fork the repo
2. Create a feature branch
3. Make your changes
4. Submit a PR

---

## 📄 License

MIT License - See LICENSE file

---

## 📞 Support

### Documentation
- [Groq Docs](https://console.groq.com/docs)
- [Retell AI Docs](https://docs.retellai.com)
- [FastAPI Docs](https://fastapi.tiangolo.com)
- [Streamlit Docs](https://docs.streamlit.io)

### Issues
- Found a bug? Open an issue on GitHub
- Have a question? Check existing issues first

---

## 🎯 Roadmap

- [ ] Add persistent database (PostgreSQL)
- [ ] Implement user authentication
- [ ] Add conversation export
- [ ] Support multiple languages
- [ ] Add sentiment analysis
- [ ] Implement rate limiting
- [ ] Add monitoring & logging
- [ ] Create Docker images
- [ ] Add GitHub Actions CI/CD

---

## ⭐ Star Us!

If this project helps you, please star it on GitHub! 🌟

---

**Made with ❤️ using Groq LLM + Retell AI + FastAPI + Streamlit**

Happy chatting! 🤖💬
