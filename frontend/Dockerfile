FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Create streamlit config directory
RUN mkdir -p ~/.streamlit

# Create streamlit config
RUN echo '[server]\nheadless = true\n' > ~/.streamlit/config.toml

# Expose port
EXPOSE 8501

# Run application
CMD ["streamlit", "run", "app.py"]
