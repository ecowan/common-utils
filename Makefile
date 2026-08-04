.PHONY: install test lint clean
install:
	pip install -r requirements.txt -r requirements-dev.txt
test:
	python -m pytest tests/ -v
lint:
	flake8 src/ tests/
clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
