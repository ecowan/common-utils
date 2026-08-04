install:
    uv sync --all-groups

test:
    uv run pytest tests/ -v

lint:
    uv run flake8 src/ tests/

run:
    uv run python -c "from common.money import Money; print(Money(cents=100))"

clean:
    find . -type d -name __pycache__ -exec rm -rf {} +
