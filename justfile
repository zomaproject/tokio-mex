set shell := ["bash", "-euo", "pipefail", "-c"]

# List the recipes
default:
    @just --list

# Install dependencies
install:
    uv sync

# Build the installable plugin into dist/
build:
    uv run python -m tokio_mex.build

test:
    uv run pytest

lint:
    uv run ruff check

fmt:
    uv run ruff check --fix

# Same checks as CI; never rewrites files
ci: lint test build

clean:
    rm -rf dist .pytest_cache .ruff_cache

outdated:
    uv tree --outdated

audit:
    uvx pip-audit

# Print the current version
version:
    @uv version --short

# Bump the version (patch|minor|major), commit and tag; publish with: git push --follow-tags
release bump:
    test "$(git branch --show-current)" = main
    test -z "$(git status --porcelain)"
    uv version --bump {{ bump }}
    git commit -am "chore(release): v$(uv version --short)"
    git tag -a "v$(uv version --short)" -m "v$(uv version --short)"
