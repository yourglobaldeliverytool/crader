FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Set environment to prevent interactive prompts
ENV DEBIAN_FRONTEND=noninteractive

# Copy requirements first for better caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create necessary directories
RUN mkdir -p logs data

# Set environment variables
ENV PYTHONUNBUFFERED=1
ENV MODE=VERIFIED_TEST

# Run the application
CMD ["python", "main.py"]