"""
Retell AI Chatbot Backend with Groq LLM (FREE)
Audio + Text Chatbot with Real-time Conversations
"""

import os
import json
import asyncio
from fastapi import FastAPI, WebSocket, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from dotenv import load_dotenv
from groq import Groq
import logging

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(title="Retell AI + Groq Chatbot Backend")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Groq client
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# System prompt for the chatbot
SYSTEM_PROMPT = """You are a helpful, friendly AI assistant powered by Groq LLM and Retell AI. 
You can have both text and voice conversations. 
Be concise, clear, and helpful in your responses.
Keep responses under 200 words for better voice readability.
Always be professional and courteous."""


class ConversationManager:
    """Manages conversation history for context awareness"""
    def __init__(self):
        self.conversations = {}
    
    def get_or_create_conversation(self, conversation_id: str):
        if conversation_id not in self.conversations:
            self.conversations[conversation_id] = {
                "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT}
                ],
                "turn_count": 0
            }
        return self.conversations[conversation_id]
    
    def add_message(self, conversation_id: str, role: str, content: str):
        conv = self.get_or_create_conversation(conversation_id)
        conv["messages"].append({
            "role": role,
            "content": content
        })
        conv["turn_count"] += 1
    
    def get_messages(self, conversation_id: str):
        conv = self.get_or_create_conversation(conversation_id)
        return conv["messages"]


# Initialize conversation manager
conversation_manager = ConversationManager()


def get_groq_response(conversation_id: str, user_message: str) -> str:
    """Get response from Groq LLM"""
    try:
        # Add user message to conversation history
        conversation_manager.add_message(conversation_id, "user", user_message)
        
        # Get messages for this conversation
        messages = conversation_manager.get_messages(conversation_id)
        
        # Call Groq API with ACTIVE model
        response = groq_client.chat.completions.create(
            model="llama-3.1-70b-versatile",  # ✅ WORKING - Currently Active Model
            messages=messages,
            max_tokens=500,
            temperature=0.7,
        )
        
        # Extract response text
        assistant_message = response.choices[0].message.content
        
        # Add assistant response to conversation history
        conversation_manager.add_message(conversation_id, "assistant", assistant_message)
        
        return assistant_message
    
    except Exception as e:
        logger.error(f"Error getting Groq response: {str(e)}")
        return "I apologize, but I encountered an error. Please try again."


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "Retell AI + Groq Chatbot Backend",
        "llm": "Groq (Free)",
        "version": "1.0"
    }


@app.post("/chat")
async def chat(request: dict):
    """
    Text chat endpoint
    Expected request format:
    {
        "conversation_id": "unique-conversation-id",
        "message": "user message"
    }
    """
    try:
        conversation_id = request.get("conversation_id", "default")
        user_message = request.get("message", "")
        
        if not user_message:
            raise HTTPException(status_code=400, detail="Message is required")
        
        # Get response from Groq
        response = get_groq_response(conversation_id, user_message)
        
        return {
            "status": "success",
            "conversation_id": conversation_id,
            "user_message": user_message,
            "assistant_message": response,
            "turn_count": conversation_manager.get_or_create_conversation(conversation_id)["turn_count"]
        }
    
    except Exception as e:
        logger.error(f"Chat error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/retell-webhook")
async def retell_webhook(request: dict):
    """
    Webhook endpoint for Retell AI
    Receives transcribed text and returns AI response
    """
    try:
        # Extract data from Retell webhook
        conversation_id = request.get("conversation_id", "default")
        user_transcript = request.get("transcript", "")
        
        logger.info(f"Retell webhook received - ConvID: {conversation_id}, Transcript: {user_transcript}")
        
        if not user_transcript:
            return {"response": "I didn't catch that. Please try again."}
        
        # Get response from Groq
        response = get_groq_response(conversation_id, user_transcript)
        
        return {
            "status": "success",
            "response": response,
            "conversation_id": conversation_id
        }
    
    except Exception as e:
        logger.error(f"Webhook error: {str(e)}")
        return {
            "status": "error",
            "response": "Sorry, I encountered an error. Please try again.",
            "error": str(e)
        }


@app.get("/conversation/{conversation_id}")
async def get_conversation_history(conversation_id: str):
    """Get conversation history"""
    try:
        conv = conversation_manager.get_or_create_conversation(conversation_id)
        
        # Filter out system message for client
        messages = [m for m in conv["messages"] if m["role"] != "system"]
        
        return {
            "conversation_id": conversation_id,
            "messages": messages,
            "turn_count": conv["turn_count"]
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/clear-conversation")
async def clear_conversation(request: dict):
    """Clear conversation history"""
    try:
        conversation_id = request.get("conversation_id", "default")
        
        if conversation_id in conversation_manager.conversations:
            del conversation_manager.conversations[conversation_id]
        
        return {
            "status": "success",
            "message": f"Conversation {conversation_id} cleared"
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/models")
async def get_available_models():
    """Get available Groq models"""
    return {
        "available_models": [
            {
                "name": "llama-3.1-70b-versatile",
                "description": "Most Powerful - ACTIVE ✅",
                "free": True
            },
            {
                "name": "llama-3.1-8b-instant",
                "description": "Fast & Lightweight",
                "free": True
            },
            {
                "name": "llama-3.2-90b-vision-preview",
                "description": "Latest with Vision",
                "free": True
            }
        ],
        "current_model": "llama-3.1-70b-versatile",
        "note": "All Groq models are free to use!",
        "last_updated": "2025"
    }


if __name__ == "__main__":
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)