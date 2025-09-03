# Base image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies (for MySQL, Kafka, etc.)
RUN apt-get update && apt-get install -y \
    gcc \
    default-libmysqlclient-dev \
    pkg-config \
    && rm -rf /var/lib/apt/lists/*

# Install pipenv tools
RUN pip install --no-cache-dir --upgrade pip setuptools wheel

# Copy requirements.txt (from either api/ or dashboard/)
COPY requirements.txt requirements.txt

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code (api/ or dashboard/ depending on build context)
COPY . .

# Expose ports (API: 5000, Dashboard: 6000)
EXPOSE 5000 6000

# Default entrypoint (can be overridden in docker-compose)
CMD ["python", "app.py"]

# Run with Gunicorn
CMD ["gunicorn", "-b", "0.0.0.0:5000", "app:app"]   # For API
# For dashboard container (6000 port):
# CMD ["gunicorn", "-b", "0.0.0.0:6000", "dashboard:app"]
