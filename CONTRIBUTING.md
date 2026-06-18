# Contributing to AI Producer Brain

## Code of Conduct

This project adheres to the Contributor Covenant [code of conduct](CODE_OF_CONDUCT.md).

## Getting Started

### Prerequisites
- Python 3.10+
- Docker & Docker Compose
- Git

### Development Setup

```bash
# Clone the repository
git clone https://github.com/ksleky-ship-it/ai-producer-brain.git
cd ai-producer-brain

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\\Scripts\\activate

# Install dependencies
pip install -e ".[dev,gpu,audio,ml]"

# Install pre-commit hooks
pre-commit install

# Start services
docker-compose up -d

# Run migrations
alembic upgrade head

# Start development server
python -m src.services.orchestrator.main
```

## Coding Standards

### Style Guide
- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- Use [Black](https://github.com/psf/black) for formatting
- Use [isort](https://pycqa.github.io/isort/) for import sorting
- Use [mypy](http://mypy-lang.org/) for type checking

### Before Committing
```bash
# Format code
black .
isort .

# Type check
mypy src/

# Lint
flake8 src/

# Run tests
pytest
```

## Testing

### Running Tests
```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src

# Run specific test file
pytest tests/unit/test_agent.py

# Run with markers
pytest -m unit
pytest -m integration
```

### Writing Tests
- Use pytest fixtures for setup/teardown
- Mock external dependencies
- Test both success and failure cases
- Use descriptive test names

```python
import pytest
from unittest.mock import Mock, patch

@pytest.fixture
def mock_agent():
    return Mock()

def test_agent_initialization(mock_agent):
    assert mock_agent is not None
```

## Pull Request Process

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Run tests and linting
5. Commit with clear messages (`git commit -m 'feat: add amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

### PR Guidelines
- Use descriptive title
- Reference related issues
- Include screenshots/videos if UI changes
- Update documentation
- Ensure CI/CD passes

## Commit Message Format

Use conventional commits:

```
feat: add new agent for music analysis
fix: resolve memory leak in orchestrator
docs: update API documentation
test: add unit tests for RAG service
refactor: restructure error handling
chore: update dependencies
```

## Documentation

- Update README.md for user-facing changes
- Update docs/ for architecture/design changes
- Add docstrings to all functions/classes
- Use type hints

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
