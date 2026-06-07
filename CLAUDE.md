# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

## Commands

```bash
# Environment (uses uv, not pip/conda)
uv sync                          # Install core deps
uv sync --extra dev              # Install with dev tools (pytest, ruff, pre-commit)
uv sync --extra docs             # Install with docs tools (mkdocs)

# Testing
uv run pytest                    # Run all tests
uv run pytest --cov              # Run tests with coverage
uv run pytest tests/test_foo.py  # Run a single test file
uv run pytest -k "test_name"     # Run a specific test by name

# Linting & formatting
uv run ruff check src/ tests/    # Lint
uv run ruff check --fix src/     # Lint with autofix
uv run ruff format src/ tests/   # Format
```

## Architecture


