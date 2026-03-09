#!/bin/bash

# Retell AI + Groq Chatbot - Quick Start Script
# This script sets up and runs the chatbot

set -e

echo "🤖 Retell AI + Groq Chatbot - Quick Start"
echo "=========================================="
echo ""

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Check Python
echo -e "${YELLOW}[1/5]${NC} Checking Python installation..."
python_version=$(python --version 2>&1 | awk '{print $2}')
if [ -z "$python_version" ]; then
    echo -e "${RED}❌ Python not found. Please install Python 3.8+${NC}"
    exit 1
fi
echo -e "${GREEN}✓ Python $python_version found${NC}"

# Check if .env exists
echo ""
echo -e "${YELLOW}[2/5]${NC} Checking environment configuration..."
if [ ! -f "backend/.env" ]; then
    echo -e "${RED}❌ .env file not found${NC}"
    echo -e "${YELLOW}Please create backend/.env file with:${NC}"
    echo ""
    echo "GROQ_API_KEY=your_groq_key_here"
    echo "RETELL_API_KEY=your_retell_key_here (optional)"
    echo ""
    echo "Steps:"
    echo "1. Get free Groq key: https://console.groq.com"
    echo "2. Copy backend/.env.example to backend/.env"
    echo "3. Add your API keys"
    exit 1
fi
echo -e "${GREEN}✓ .env file found${NC}"

# Install backend dependencies
echo ""
echo -e "${YELLOW}[3/5]${NC} Installing backend dependencies..."
cd backend
pip install -q -r requirements.txt
cd ..
echo -e "${GREEN}✓ Backend dependencies installed${NC}"

# Install frontend dependencies
echo ""
echo -e "${YELLOW}[4/5]${NC} Installing frontend dependencies..."
cd frontend
pip install -q -r requirements.txt
cd ..
echo -e "${GREEN}✓ Frontend dependencies installed${NC}"

# Start services
echo ""
echo -e "${YELLOW}[5/5]${NC} Starting services..."
echo -e "${GREEN}✓ All checks passed!${NC}"
echo ""
echo "=========================================="
echo -e "${GREEN}Ready to start!${NC}"
echo "=========================================="
echo ""
echo "Start the backend in Terminal 1:"
echo -e "${YELLOW}cd backend && python main.py${NC}"
echo ""
echo "Start the frontend in Terminal 2:"
echo -e "${YELLOW}cd frontend && streamlit run app.py${NC}"
echo ""
echo "Then open: ${YELLOW}http://localhost:8501${NC}"
echo ""
echo "Enjoy chatting! 🎉"
