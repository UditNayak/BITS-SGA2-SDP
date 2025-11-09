# Base image
FROM python:3.11-slim

# Set metadata labels
LABEL maintainer="udit027"
LABEL description="Flask web application for Docker demonstration"
LABEL version="1.0"

# Set working directory in container
WORKDIR /app

# Copy requirements file first for better caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY app.py .

# Expose port 5001 for Flask application
EXPOSE 5001

# Set environment variables
ENV FLASK_APP=app.py
ENV PYTHONUNBUFFERED=1

# Run the application
CMD ["python", "app.py"]