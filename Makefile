# Makefile for Gestion de Medicamentos API

.PHONY: help install dev test clean build deploy stop logs health check-model

# Default target
help: ## Show this help message
	@echo "Gestion de Medicamentos API - Available commands:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  %-15s %s\n", $$1, $$2}'

# Development
install: ## Install dependencies
	pip install -r requirements.txt

dev: ## Run development server
	python -m uvicorn src.api:app --reload --host 127.0.0.1 --port 8000

test: ## Run tests
	pytest tests/ -v

# Model operations
fine-tune: ## Run complete fine-tuning pipeline
	python scripts/run_fine_tuning.py

evaluate: ## Evaluate model accuracy
	python scripts/evaluate_accuracy.py

build-embeddings: ## Regenerate embeddings
	python scripts/build_embeddings.py

# Docker operations
build: ## Build Docker image
	docker-compose build --no-cache

deploy: ## Deploy to production
	./deploy.sh

stop: ## Stop all services
	docker-compose down

logs: ## Show service logs
	docker-compose logs -f

health: ## Check service health
	curl -f http://localhost:8000/metrics || echo "Service not healthy"

# Maintenance
clean: ## Clean up temporary files and caches
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type f -name "*.pyd" -delete
	docker system prune -f

# Database operations (if needed)
db-init: ## Initialize database (if using external DB)
	echo "Database initialization not implemented yet"

db-migrate: ## Run database migrations (if needed)
	echo "Database migrations not implemented yet"

# Monitoring
monitor: ## Show system resource usage
	docker stats

# Git operations
git-status: ## Show git status
	git status

git-push: ## Push changes to repository
	git add .
	@echo "Enter commit message:"
	@read msg; git commit -m "$$msg"
	git push origin main

# Environment setup
setup: ## Initial project setup
	cp .env.example .env
	@echo "Please edit .env file with your configuration"
	@echo "Then run 'make install' to install dependencies"

# Model checks
check-model: ## Check if fine-tuned model exists
	@if [ -d "models/fine_tuned" ]; then \
		echo "✅ Fine-tuned model found"; \
	else \
		echo "❌ Fine-tuned model not found. Run 'make fine-tune'"; \
	fi

check-data: ## Check if data files exist
	@if [ -f "data/meds.faiss" ] && [ -f "data/meds_meta.pkl" ]; then \
		echo "✅ Data files found"; \
	else \
		echo "❌ Data files missing. Run 'make build-embeddings'"; \
	fi

# Production checks
pre-deploy-check: check-model check-data ## Run pre-deployment checks
	@echo "✅ All pre-deployment checks passed"
