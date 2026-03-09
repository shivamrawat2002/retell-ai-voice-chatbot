# ⚡ Quick Reference Guide

## 🚀 Get Started in 5 Minutes

### 1. Get Free API Keys (2 minutes)
```
Groq: https://console.groq.com → Copy API key
Retell: https://retellai.com → Copy API key (optional)
```

### 2. Setup Project (3 minutes)
```bash
# Clone
git clone <this-repo>
cd retell-groq-chatbot

# Backend setup
cd backend
cp .env.example .env
# Add GROQ_API_KEY to .env
pip install -r requirements.txt

# Frontend setup (in new terminal)
cd frontend
pip install -r requirements.txt
```

### 3. Run (Start here!)
```bash
# Terminal 1: Backend
cd backend && python main.py
# Runs on http://localhost:8000

# Terminal 2: Frontend
cd frontend && streamlit run app.py
# Runs on http://localhost:8501
```

### 4. Chat! 🎉
- Open http://localhost:8501
- Type message
- Click Send
- AI responds!

---

## 📁 Project Structure

```
retell-groq-chatbot/
├── backend/
│   ├── main.py          ← API server (FastAPI + Groq)
│   ├── requirements.txt  ← Python packages
│   ├── .env.example     ← Copy to .env
│   └── Dockerfile       ← For Docker
├── frontend/
│   ├── app.py          ← Chat UI (Streamlit)
│   ├── requirements.txt ← Streamlit packages
│   └── Dockerfile      ← For Docker
├── README.md           ← Full documentation
├── SETUP.md            ← Detailed setup guide
├── API_DOCS.md         ← API reference
└── docker-compose.yml  ← Docker setup
```

---

## 🔑 API Keys

### Groq (Required - FREE)
1. https://console.groq.com
2. Sign up (free)
3. Create API key
4. Add to backend/.env

### Retell AI (Optional - for voice)
1. https://retellai.com
2. Sign up (free trial)
3. Create API key
4. Add to backend/.env

---

## 🛠️ Common Commands

```bash
# Start backend
cd backend && python main.py

# Start frontend
cd frontend && streamlit run app.py

# Start with Docker
docker-compose up -d

# Stop Docker
docker-compose down

# Test backend health
curl http://localhost:8000/health

# View conversation history
curl http://localhost:8000/conversation/conv_123

# Clear conversation
curl -X POST http://localhost:8000/clear-conversation \
  -H "Content-Type: application/json" \
  -d '{"conversation_id": "conv_123"}'
```

---

## 🐛 Troubleshooting

| Problem | Solution |
|---------|----------|
| Backend won't start | `pip install -r requirements.txt` |
| Port 8000 in use | Change port in .env or kill process |
| Frontend can't connect | Check backend URL in Streamlit settings |
| No response from Groq | Verify API key in .env |
| Slow responses | Switch to Mixtral model |

---

## 💻 File Descriptions

### backend/main.py
- FastAPI server
- Groq LLM integration
- Conversation management
- Retell webhook endpoint

### frontend/app.py
- Streamlit UI
- Chat interface
- Settings panel
- Message history display

### .env
```
GROQ_API_KEY=gsk_your_key
RETELL_API_KEY=your_key
PORT=8000
```

---

## 🔗 Useful Links

- 🟣 [Groq Console](https://console.groq.com)
- 📱 [Retell AI Dashboard](https://retellai.com/dashboard)
- 📚 [FastAPI Docs](http://localhost:8000/docs)
- 🎨 [Streamlit Docs](https://docs.streamlit.io)

---

## 💡 Tips

1. **Customize system prompt:**
   - Edit `SYSTEM_PROMPT` in `backend/main.py`
   - Change behavior and personality

2. **Change LLM model:**
   - In `backend/main.py`, line ~90
   - Options: mixtral-8x7b, llama2-70b, gemma-7b-it

3. **Add to .gitignore:**
   ```
   .env
   __pycache__
   *.pyc
   .streamlit/secrets.toml
   ```

4. **Deploy:**
   - Docker: `docker-compose up`
   - Railway: Push to GitHub
   - Heroku: `git push heroku main`

---

## 📊 Feature Checklist

- ✅ Text chat
- ✅ Conversation history
- ✅ Real-time responses
- ✅ Clean UI
- ✅ FREE LLM (Groq)
- ✅ Voice-ready (Retell AI)
- ✅ Production-ready
- ✅ Fully documented

---

## 🚀 Next Steps

1. **Clone project**
2. **Add API keys**
3. **Install dependencies**
4. **Run backend & frontend**
5. **Chat!** 🎉
6. **Customize** system prompt
7. **Deploy** to production

---

## 🆘 Need Help?

- 📖 Read SETUP.md (detailed guide)
- 📚 Check API_DOCS.md (API reference)
- 🐛 GitHub Issues (bug reports)
- 💬 GitHub Discussions (questions)

---

**Ready? Let's go! 🚀**

```bash
cd retell-groq-chatbot
# Follow the 5-minute guide above
```

Happy chatting! 🤖💬
