.PHONY: install
install: ## Install project
	@echo "Installing project for development..."
	@uv sync -- clickup-exporter 
	@uv sync --project export-site 
# 	@uv run pre-commit install

.PHONY: install-prod
install-prod: ## Install project for prod
	@echo "Installing project for production..."
	@uv sync --directory export-site --no-editable --no-dev --locked

# .PHONY: check
# check: ## Run code quality tools.
# 	@echo "🚀 Checking lock file consistency with 'pyproject.toml'"
# 	@uv lock --locked
# 	@echo "🚀 Linting code: Running pre-commit"
# 	@uv run pre-commit run -a
# 	@echo "🚀 Static type checking: Running mypy"
# 	@uv run mypy

export: ## Export ClickUp workspace docs
	@echo "Exporting workspace docs..."
	@uv run export

.PHONY: test
test: ## Test the code with pytest
	@echo "Running pytest..."
	@echo "Testing clickup-exporter"
	@uv run --project clickup-exporter pytest clickup-exporter/src/tests -s
	@echo "Testing export-site"
	@cd export-site && DJANGO_SETTINGS_MODULE=exportsite.settings.development SECRET_KEY=django-insecure-test-key uv run pytest -s
# 	@uv run python -m pytest --cov --cov-config=pyproject.toml --cov-report=xml

.PHONY: build-css
build-css: ## Build Tailwind CSS theme
	@echo "🚀 Building Tailwind CSS"
	@uv run --project export-site python export-site/manage.py tailwind build

.PHONY: build
build: clean-build ## Build wheel file
	@echo "🚀 Creating wheel file"
	@uvx --from build pyproject-build --installer uv

.PHONY: clean-build
clean-build: ## Clean build artifacts
	@echo "🚀 Removing build artifacts"
	@uv run python -c "import shutil; import os; shutil.rmtree('dist') if os.path.exists('dist') else None"

# https://django-tailwind.readthedocs.io/en/latest/usage.html#running-in-development-mode
.PHONY: start-dev-css
start-dev-css: ## Start django tailwind local dev server
	@echo "Starting django tailwind local dev server 🤖"
	@uv -v run --project export-site python export-site/manage.py tailwind start

.PHONY: start-dev
start-dev: ## Start django local dev server
	@echo "Starting django project with runserver 🤖"
	@uv run --project export-site python export-site/manage.py runserver

.PHONY: serve
serve: ## Serve project with uvicorn
	@echo "Starting django project with uvicorn 🤖"
	@uv run --project export-site python -m uvicorn --app-dir exportsite/ exportsite.wsgi:application

.PHONY: up
up: ## Start the site container in the background
	@docker compose up -d --build

.PHONY: logs
logs: ## Tail logs for the site container
	@docker compose logs -f site

.PHONY: help
help:
	@uv run python -c "import re; \
	[[print(f'\033[36m{m[0]:<20}\033[0m {m[1]}') for m in re.findall(r'^([a-zA-Z_-]+):.*?## (.*)$$', open(makefile).read(), re.M)] for makefile in ('$(MAKEFILE_LIST)').strip().split()]"

.DEFAULT_GOAL := help
