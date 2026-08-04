# common-utils task runner

install:
    uv sync --all-groups

test:
    uv run pytest tests/ -v

lint:
    uv run flake8 src/ tests/

run:
    uv run python -c "from common.money import Money, now_stamp; print(Money(cents=100), now_stamp())"

clean:
    find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
