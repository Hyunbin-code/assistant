# Contributing to Context-Aware Assistant
# 기여 가이드

Thank you for your interest in contributing to Context-Aware Assistant! 🎉

컨텍스트 인식 어시스턴트에 기여해 주셔서 감사합니다! 🎉

## 🌟 How to Contribute / 기여 방법

### 1. Report Bugs / 버그 제보
- Use GitHub Issues
- Include detailed reproduction steps
- Provide system information (OS, Python version, etc.)
- Include relevant logs

### 2. Suggest Features / 기능 제안
- Open a GitHub Issue with the "enhancement" label
- Describe the use case and benefit
- Discuss implementation approach

### 3. Submit Code / 코드 제출
Follow the process below:

## 🔧 Development Setup / 개발 환경 설정

1. **Fork and Clone**
```bash
git clone https://github.com/yourusername/context-aware-assistant.git
cd context-aware-assistant
```

2. **Create Virtual Environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install Dependencies**
```bash
pip install -r requirements-dev.txt
```

4. **Set Up Configuration**
```bash
cp .env.example .env
# Edit .env with your API keys
```

5. **Run Tests**
```bash
pytest tests/
```

## 📝 Coding Standards / 코딩 표준

### Code Style
We use:
- **Black** for code formatting
- **isort** for import sorting
- **mypy** for type checking
- **flake8** for linting

Run before committing:
```bash
# Format code
black .
isort .

# Type check
mypy assistant/

# Lint
flake8 assistant/
```

### Commit Messages
Follow conventional commits:
```
feat: Add voice wake word detection
fix: Fix memory leak in screen recorder
docs: Update API documentation
test: Add tests for context retrieval
refactor: Simplify summarization logic
perf: Optimize video encoding
```

### Type Hints
Always use type hints:
```python
def summarize_video(self, video_path: str, model: str = "gpt-4-vision") -> Summary:
    """Summarize video content"""
    ...
```

### Documentation
- Add docstrings to all public functions/classes
- Use Google-style docstrings
- Include examples in docstrings

Example:
```python
def get_context(self, minutes: int = 5) -> List[Context]:
    """
    Get recent context history

    Args:
        minutes: Number of minutes to look back

    Returns:
        List of context items, most recent first

    Raises:
        ValueError: If minutes is negative

    Examples:
        >>> assistant = ContextAssistant()
        >>> contexts = assistant.get_context(minutes=10)
        >>> print(contexts[0].summary)
    """
    ...
```

## 🧪 Testing / 테스트

### Writing Tests
- Write tests for all new features
- Aim for >80% code coverage
- Use pytest fixtures for common setup
- Mock external services (LLM APIs, etc.)

### Test Structure
```python
import pytest
from assistant.context_manager import ScreenRecorder

class TestScreenRecorder:
    """Tests for ScreenRecorder"""

    @pytest.fixture
    def recorder(self):
        """Create recorder instance"""
        return ScreenRecorder()

    def test_start_recording(self, recorder):
        """Test that recording starts successfully"""
        recorder.start_recording()
        assert recorder.is_recording is True

    def test_exclude_window(self, recorder):
        """Test window exclusion"""
        recorder.exclude_window("Keychain Access")
        assert "Keychain Access" in recorder.excluded_windows
```

### Running Tests
```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=assistant --cov-report=html

# Run specific test file
pytest tests/test_context_manager/test_recorder.py

# Run tests matching pattern
pytest -k "test_recording"

# Skip slow tests
pytest -m "not slow"
```

## 🎯 Pull Request Process / PR 프로세스

1. **Create Feature Branch**
```bash
git checkout -b feature/your-feature-name
```

2. **Make Changes**
- Write code
- Add tests
- Update documentation

3. **Run Quality Checks**
```bash
# Format
black .
isort .

# Type check
mypy assistant/

# Test
pytest
```

4. **Commit Changes**
```bash
git add .
git commit -m "feat: Add your feature"
```

5. **Push and Create PR**
```bash
git push origin feature/your-feature-name
```
Then open a Pull Request on GitHub

6. **PR Requirements**
- [ ] All tests pass
- [ ] Code is formatted (black, isort)
- [ ] Type checks pass (mypy)
- [ ] Documentation updated
- [ ] CHANGELOG.md updated (if user-facing change)

## 🏗️ Project Structure / 프로젝트 구조

See [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) for detailed architecture.

Key areas for contribution:

### High Priority
- **Context Manager**: Screen recording, summarization
- **System Monitor**: Application tracking, battery monitoring
- **AI Engine**: LLM integration, prompt engineering

### Medium Priority
- **Voice Interface**: STT, TTS, wake word detection
- **API Server**: REST API, WebSocket

### Future
- **MCP Integration**: Model Context Protocol
- **Proactive Assistance**: Error detection, smart notifications

## 📚 Resources / 참고 자료

- [Development Roadmap](ROADMAP.md)
- [Architecture Overview](docs/architecture.md)
- [API Reference](docs/api_reference.md)
- [Configuration Guide](docs/configuration.md)

## 💡 Ideas for Contribution / 기여 아이디어

### Beginner-Friendly
- [ ] Add more test cases
- [ ] Improve documentation
- [ ] Add type hints to existing code
- [ ] Fix typos
- [ ] Add examples

### Intermediate
- [ ] Implement new summarization prompts
- [ ] Add support for new LLM providers
- [ ] Optimize video compression
- [ ] Add new system monitors (network, disk I/O)

### Advanced
- [ ] Implement local LLM support
- [ ] Build custom MCP servers
- [ ] Add multi-device sync
- [ ] Implement pattern learning
- [ ] Create IDE plugins

## 🤝 Code Review Process / 코드 리뷰 프로세스

All PRs require:
1. At least one approval from maintainers
2. All CI checks passing
3. No unresolved conversations

Reviewers will check:
- Code quality and style
- Test coverage
- Documentation
- Performance implications
- Security considerations (especially for privacy-sensitive features)

## 🔒 Security / 보안

### Reporting Security Issues
**DO NOT** open public issues for security vulnerabilities.

Instead, email: security@context-aware-assistant.dev

### Privacy Considerations
When contributing, always consider:
- User data is sensitive (screen recordings, clipboard, etc.)
- Encryption must be used for stored data
- API keys must never be logged
- Default to local-first, opt-in for cloud

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

## ❓ Questions?

- GitHub Discussions: Ask questions
- Discord: Join our community (link TBD)
- Email: contact@context-aware-assistant.dev

Thank you for contributing! 🙏
