# Variables
PYTHON=python
PIP=pip
VENV=venv
DOCKER=docker
DOCKER_COMPOSE=docker-compose

# Default target
help:
	@echo "Available commands:"
	@echo "  make venv        - Create virtual environment"
	@echo "  make install     - Install all dependencies"
	@echo "  make run-api     - Run API service locally"
	@echo "  make run-dashboard - Run Dashboard locally"
	@echo "  make train       - Train fraud detection model"
	@echo "  make test        - Run model tests"
	@echo "  make up          - Start all services with Docker"
	@echo "  make down        - Stop Docker services"
	@echo "  make clean       - Remove cache & temp files"

# Create virtual environment
venv:
	$(PYTHON) -m venv $(VENV)

# Install dependencies
install:
	$(VENV)/Scripts/$(PIP) install -r requirements.txt

# Run API locally
run-api:
	$(VENV)/Scripts/$(PYTHON) api/app.py

# Run Dashboard locally
run-dashboard:
	$(VENV)/Scripts/$(PYTHON) dashboard/dashboard.py

# Train fraud detection model
train:
	$(VENV)/Scripts/$(PYTHON) model/train_model.py

# Test model
test:
	$(VENV)/Scripts/$(PYTHON) model/test_model.py

# Start Docker services
up:
	$(DOCKER_COMPOSE) up --build

# Stop Docker services
down:
	$(DOCKER_COMPOSE) down

# Clean cache files
clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
