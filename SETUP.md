# 🚀 Complete Setup Guide - Retell AI + Groq Chatbot

## Prerequisites

- Python 3.8+ installed
- Git installed
- Free Groq API key
- Free Retell AI API key (optional for voice)

---

## Step 1: Get Free API Keys

### A. Groq API Key (Required - FREE)

1. Go to https://console.groq.com
2. Click "Sign Up" (or "Sign In" if you have account)
3. Create account with email
4. Verify email
5. Go to API Keys section
6. Click "Create New API Key"
7. Copy the key (starts with `gsk_`)

✅ **Cost**: $0 (FREE!)

### B. Retell AI API Key (Optional - for voice)

1. Go to https://retellai.com
2. Click "Sign Up"
3. Create account
4. Go to Dashboard
5. Create new agent
6. Go to API section
7. Generate API key

✅ **Cost**: Free trial included!

---

## Step 2: Clone the Project

```bash
# Navigate to where you want the project
cd ~/projects

# Clone the repository
git clone https://github.com/YOUR_USERNAME/retell-groq-chatbot.git

# Enter the directory
cd retell-groq-chatbot

# List files to verify
ls -la
```

Expected structure:
```
retell-groq-chatbot/
├── backend/
│   ├── main.py
│   ├── requirements.txt
│   ├── .env.example
│   └── Dockerfile
├── frontend/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
├── README.md
├── docker-compose.yml
└── SETUP.md
```

---

## Step 3: Setup Backend

### 3.1 Create Environment File

```bash
# Navigate to backend directory
cd backend

# Copy example file
cp .env.example .env

# Edit the file (use your preferred editor)
nano .env
# or
vim .env
# or on Windows:
notepad .env
```

### 3.2 Add API Keys to .env

Open `.env` and add your keys:

```
GROQ_API_KEY=gsk_YOUR_GROQ_KEY_HERE
RETELL_API_KEY=your_retell_key_here
PORT=8000
HOST=0.0.0.0
```

Save the file (Ctrl+S for nano, :wq for vim)

### 3.3 Install Backend Dependencies

```bash
# Still in backend directory
pip install -r requirements.txt

# Verify installation
pip list | grep -E "fastapi|groq|uvicorn"
```

Expected output:
```
fastapi            0.104.1
groq               0.4.2
uvicorn            0.24.0
```

### 3.4 Test Backend

```bash
# Run the backend
python main.py
```

Expected output:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete
```

✅ Backend is running!

To test, open in new terminal:
```bash
curl http://localhost:8000/health
```

Response:
```json
{
  "status": "healthy",
  "service": "Retell AI + Groq Chatbot Backend",
  "llm": "Groq (Free)",
  "version": "1.0"
}
```

---

## Step 4: Setup Frontend

### 4.1 Install Frontend Dependencies

```bash
# In new terminal, navigate to frontend
cd retell-groq-chatbot/frontend

pip install -r requirements.txt

# Verify
pip list | grep streamlit
```

### 4.2 Run Frontend

```bash
# In the frontend directory
streamlit run app.py
```

Expected output:
```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501
```

✅ Frontend is running!

---

## Step 5: Use the Chatbot

1. Open browser: http://localhost:8501
2. You should see the Streamlit interface
3. Type a message in the input box
4. Click "Send"
5. Wait for response (2-5 seconds)
6. See AI response!

### Test Messages

Try these to test:
- "What is Groq LLM?"
- "How does this chatbot work?"
- "Tell me a joke"
- "What can you help me with?"
- "Explain quantum computing"

---

## Step 6: Optional - Enable Voice (Retell AI)

### 6.1 Create Retell Agent

1. Go to https://retellai.com/dashboard
2. Click "Create New Agent"
3. Fill in details:
   - Name: "Groq Chatbot"
   - Voice: Select any voice
4. Save agent
5. Copy Agent ID

### 6.2 Configure Webhook

1. In agent settings
2. Find "Webhook URL" section
3. Enter: `http://localhost:8000/retell-webhook`
4. Save

### 6.3 Test Voice

1. In Retell dashboard
2. Click "Call Agent"
3. Speak to the agent
4. Agent will respond with voice

✅ Voice is working!

---

## Step 7: Deploy (Optional)

### Option A: Docker Deployment

```bash
# In project root directory
docker-compose up -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f backend
docker-compose logs -f frontend

# Stop
docker-compose down
```

### Option B: Heroku Deployment

```bash
# Install Heroku CLI
curl https://cli.heroku.com/install.sh | sh

# Login
heroku login

# Create app
heroku create your-app-name

# Set environment variables
heroku config:set GROQ_API_KEY=your_key
heroku config:set RETELL_API_KEY=your_key

# Deploy
git push heroku main
```

### Option C: Railway Deployment

```bash
# Go to https://railway.app
# Connect GitHub repository
# Add environment variables
# Deploy automatically
```

---

## Troubleshooting

### Backend won't start

**Error: `ModuleNotFoundError: No module named 'fastapi'`**
```bash
# Solution: Install requirements
pip install -r requirements.txt
```

**Error: `Address already in use`**
```bash
# Port 8000 is in use
# Solution 1: Change port in .env
# Solution 2: Kill process
lsof -i :8000
kill -9 <PID>
```

### Frontend can't connect to backend

**Error: `ConnectionError`**
```bash
# Solution 1: Check backend is running
curl http://localhost:8000/health

# Solution 2: Check backend URL in frontend settings
# In Streamlit UI: Settings → Backend URL → http://localhost:8000

# Solution 3: Check firewall
# Allow port 8000
```

### Groq API errors

**Error: `Invalid API key`**
```bash
# Solution: Verify API key in .env
echo $GROQ_API_KEY
# Should show your key (not empty)

# If empty, reload terminal or set manually:
export GROQ_API_KEY=gsk_your_key
```

### Slow responses

**Issue: Takes >10 seconds to respond**
```bash
# Solution 1: Check internet connection
ping google.com

# Solution 2: Switch to faster model (Mixtral 8x7B)
# Edit backend/main.py line ~90
# Change model="mixtral-8x7b-32768"

# Solution 3: Check Groq API status
# Visit https://status.groq.com
```

---

## Verification Checklist

- [x] Python 3.8+ installed: `python --version`
- [x] Groq API key obtained: ✓
- [x] Retell AI API key obtained: ✓ (optional)
- [x] Project cloned: `ls -la retell-groq-chatbot`
- [x] .env file created: `cat backend/.env`
- [x] Backend dependencies installed: `pip list | grep fastapi`
- [x] Backend running: `curl http://localhost:8000/health`
- [x] Frontend dependencies installed: `pip list | grep streamlit`
- [x] Frontend running: `curl http://localhost:8501`
- [x] Can send message and get response: ✓

---

## Next Steps

1. **Customize the chatbot**
   - Edit `SYSTEM_PROMPT` in `backend/main.py`
   - Change behavior and personality
   - Add custom instructions

2. **Add database**
   - Store conversations permanently
   - PostgreSQL or SQLite

3. **Deploy to production**
   - Use Railway, Heroku, or AWS
   - Set up custom domain
   - Enable SSL/TLS

4. **Add voice support**
   - Connect Retell AI fully
   - Configure telephony
   - Add call recordings

5. **Monitor and logs**
   - Add logging to backend
   - Monitor API usage
   - Track errors

---

## Resources

- 📚 [Groq Documentation](https://console.groq.com/docs)
- 📚 [Retell AI Docs](https://docs.retellai.com)
- 📚 [FastAPI Docs](https://fastapi.tiangolo.com)
- 📚 [Streamlit Docs](https://docs.streamlit.io)
- 💬 [GitHub Issues](https://github.com/YOUR_USERNAME/retell-groq-chatbot/issues)

---

## Support

- Have questions? Check GitHub issues
- Found a bug? Open an issue
- Want to contribute? Submit a PR

---

**🎉 Congratulations! Your chatbot is ready!**

Keep chatting! 🤖💬
