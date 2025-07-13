.PHONY: install
install: ## Install project
	@echo "Installing project for development..."
	@uv sync
# 	@uv run pre-commit install

.PHONY: install-prod
install-prod: ## Install project for prod
	@echo "Installing project for production..."
	@uv sync --no-dev --locked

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
	@echo "Testing code: Running pytest..."
	@uv run pytest -s
# 	@uv run python -m pytest --cov --cov-config=pyproject.toml --cov-report=xml

.PHONY: build-css
build-css: ## Build Tailwind CSS theme
	@echo "🚀 Building Tailwind CSS"
	@uv run python exportsite/manage.py tailwind build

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
	@uv run python exportsite/manage.py tailwind start

.PHONY: start-dev
start-dev: ## Start django local dev server
	@echo "Starting django project with runserver 🤖"
	@uv run python exportsite/manage.py runserver

# .PHONY: serve
# serve: ## Serve project with uvicorn
# 	@echo "Starting django project with uvicorn 🤖"
# 	@uv run python -m uvicorn --app-dir wishlistapp/ wishlist.asgi:application

.PHONY: help
help:
	@uv run python -c "import re; \
	[[print(f'\033[36m{m[0]:<20}\033[0m {m[1]}') for m in re.findall(r'^([a-zA-Z_-]+):.*?## (.*)$$', open(makefile).read(), re.M)] for makefile in ('$(MAKEFILE_LIST)').strip().split()]"

.DEFAULT_GOAL := help
