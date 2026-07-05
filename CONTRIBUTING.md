# Contributing to AI Policy Generator

First off, thanks for taking the time to contribute! 🎉

## Code of Conduct

Be respectful and constructive in all interactions with other contributors.

## How Can I Contribute?

### Reporting Bugs

- Check if the issue already exists
- Provide a clear description
- Include steps to reproduce
- Mention your Python version and OS

### Suggesting Enhancements

- Use a clear, descriptive title
- Provide a step-by-step description
- Explain why this enhancement would be useful
- List some examples of other tools with this feature

### Pull Requests

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes with clear messages
4. Push to your fork
5. Open a Pull Request with a clear description

## Development Setup

```bash
# Clone your fork
git clone https://github.com/your-username/ai-policy-generator.git

# Create virtual environment
cd ai-policy-generator/backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
pip install pytest pytest-cov

# Run tests
pytest

# Start development server
python main.py
```

## Style Guide

- Follow PEP 8
- Use meaningful variable names
- Add docstrings to functions
- Keep functions focused and small
- Comment complex logic

## Commit Messages

- Use present tense ("Add feature" not "Added feature")
- Use imperative mood ("Move cursor to..." not "Moves cursor to...")
- Limit the first line to 72 characters or less
- Reference issues and pull requests liberally after the first line

## Testing

- Write tests for new features
- Ensure all tests pass before submitting
- Aim for at least 80% code coverage

## Documentation

- Update README if changing functionality
- Add docstrings to new functions
- Update QUICKSTART if setup changes

## Questions?

Feel free to open an issue with the label `question`.

---

Thank you for contributing! ❤️
