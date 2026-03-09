# 📚 API Documentation - Retell AI + Groq Chatbot

## Base URL

```
http://localhost:8000
```

---

## Endpoints

### 1. Health Check

**Endpoint:** `GET /health`

**Description:** Check if the backend is running

**Response:**
```json
{
  "status": "healthy",
  "service": "Retell AI + Groq Chatbot Backend",
  "llm": "Groq (Free)",
  "version": "1.0"
}
```

**Status Code:** `200`

---

### 2. Send Chat Message

**Endpoint:** `POST /chat`

**Description:** Send a message and get AI response

**Request Body:**
```json
{
  "conversation_id": "conv_12345",
  "message": "What is AI?"
}
```

**Parameters:**
- `conversation_id` (string, required): Unique identifier for conversation
- `message` (string, required): User message

**Response:**
```json
{
  "status": "success",
  "conversation_id": "conv_12345",
  "user_message": "What is AI?",
  "assistant_message": "Artificial Intelligence (AI) is...",
  "turn_count": 1
}
```

**Status Code:** 
- `200` - Success
- `400` - Missing message parameter
- `500` - Server error

**Example (cURL):**
```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{
    "conversation_id": "conv_123",
    "message": "Hello, how are you?"
  }'
```

**Example (Python):**
```python
import requests

response = requests.post(
    "http://localhost:8000/chat",
    json={
        "conversation_id": "conv_123",
        "message": "Hello, how are you?"
    }
)

print(response.json()["assistant_message"])
```

**Example (JavaScript):**
```javascript
fetch('http://localhost:8000/chat', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    conversation_id: 'conv_123',
    message: 'Hello, how are you?'
  })
})
.then(r => r.json())
.then(data => console.log(data.assistant_message))
```

---

### 3. Retell AI Webhook

**Endpoint:** `POST /retell-webhook`

**Description:** Webhook for Retell AI to send transcribed audio and receive response

**Request Body:**
```json
{
  "conversation_id": "conv_12345",
  "transcript": "What time is it?"
}
```

**Parameters:**
- `conversation_id` (string, required): Conversation ID from Retell
- `transcript` (string, required): Transcribed text from user

**Response:**
```json
{
  "status": "success",
  "response": "It is currently 3:45 PM...",
  "conversation_id": "conv_12345"
}
```

**Status Code:**
- `200` - Success
- `500` - Error (will return error response)

**Setup in Retell Dashboard:**
1. Go to Agent Settings
2. Find Webhook URL field
3. Enter: `http://localhost:8000/retell-webhook`
4. Save

---

### 4. Get Conversation History

**Endpoint:** `GET /conversation/{conversation_id}`

**Description:** Retrieve all messages in a conversation

**Path Parameters:**
- `conversation_id` (string, required): ID of conversation

**Response:**
```json
{
  "conversation_id": "conv_12345",
  "messages": [
    {
      "role": "user",
      "content": "What is AI?"
    },
    {
      "role": "assistant",
      "content": "AI is Artificial Intelligence..."
    }
  ],
  "turn_count": 1
}
```

**Status Code:** `200`

**Example:**
```bash
curl http://localhost:8000/conversation/conv_123
```

---

### 5. Clear Conversation

**Endpoint:** `POST /clear-conversation`

**Description:** Delete conversation history

**Request Body:**
```json
{
  "conversation_id": "conv_12345"
}
```

**Parameters:**
- `conversation_id` (string, required): Conversation to clear

**Response:**
```json
{
  "status": "success",
  "message": "Conversation conv_12345 cleared"
}
```

**Status Code:** `200`

**Example:**
```bash
curl -X POST http://localhost:8000/clear-conversation \
  -H "Content-Type: application/json" \
  -d '{"conversation_id": "conv_123"}'
```

---

### 6. Get Available Models

**Endpoint:** `GET /models`

**Description:** Get list of available Groq models

**Response:**
```json
{
  "available_models": [
    "mixtral-8x7b-32768",
    "llama2-70b-4096",
    "gemma-7b-it"
  ],
  "current_model": "mixtral-8x7b-32768",
  "note": "All Groq models are free to use!"
}
```

**Status Code:** `200`

**Example:**
```bash
curl http://localhost:8000/models
```

---

## Error Handling

### Error Response Format

```json
{
  "detail": "Error message here"
}
```

### Common Errors

**400 - Bad Request**
```json
{
  "detail": "Message is required"
}
```

**500 - Internal Server Error**
```json
{
  "detail": "Invalid API key or service unavailable"
}
```

---

## Rate Limits

- **Free Groq Account:** ~2 requests/second
- **Paid Groq Account:** Higher limits

Monitor usage at: https://console.groq.com

---

## Authentication

Currently, no authentication is required for local development.

**For production**, add API key authentication:

```python
@app.post("/chat")
async def chat(request: dict, api_key: str = Header(None)):
    if api_key != os.getenv("API_KEY"):
        raise HTTPException(status_code=401, detail="Invalid API key")
```

---

## Conversation ID Format

Recommended format for conversation_id:
```
conv_{timestamp}_{user_id}
```

Examples:
```
conv_1704067200_user123
conv_1704067200_user456
default  # For anonymous users
```

---

## Response Time

| Endpoint | Time |
|----------|------|
| `/health` | <10ms |
| `/chat` | 2-5s (Groq API) |
| `/retell-webhook` | 2-5s (Groq API) |
| `/conversation/{id}` | <100ms |
| `/models` | <50ms |

---

## Example Integration

### Flask Web App

```python
from flask import Flask, request, jsonify
import requests

app = Flask(__name__)
BACKEND_URL = "http://localhost:8000"

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    response = requests.post(
        f"{BACKEND_URL}/chat",
        json=data
    )
    return jsonify(response.json())

if __name__ == "__main__":
    app.run(debug=True)
```

### Next.js App

```typescript
export async function POST(request: Request) {
  const data = await request.json();
  
  const response = await fetch("http://localhost:8000/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data)
  });
  
  return response.json();
}
```

### Mobile App (React Native)

```javascript
const sendMessage = async (message) => {
  try {
    const response = await fetch('http://localhost:8000/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        conversation_id: 'mobile_user',
        message: message
      })
    });
    
    const data = await response.json();
    return data.assistant_message;
  } catch (error) {
    console.error(error);
  }
};
```

---

## Debugging

### Enable Verbose Logging

Edit `backend/main.py`:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Test Endpoints with Postman

1. Download Postman
2. Create new request
3. Method: POST
4. URL: http://localhost:8000/chat
5. Headers: Content-Type: application/json
6. Body:
```json
{
  "conversation_id": "test",
  "message": "Hello"
}
```
7. Click Send

---

## Webhook Testing

Use RequestBin to test webhooks:

1. Go to https://requestbin.com
2. Create new endpoint
3. Copy URL
4. Update RETELL_WEBHOOK_URL in code
5. Receive webhook payloads

---

## Support

- 📚 [API Docs](../README.md)
- 🐛 [GitHub Issues](https://github.com/YOUR_USERNAME/retell-groq-chatbot/issues)
- 💬 [Discussions](https://github.com/YOUR_USERNAME/retell-groq-chatbot/discussions)

---

**Happy coding!** 🚀
