# Context-Aware AI Assistant
# 맥락을 이해하는 AI 어시스턴트

> An intelligent LLM-based assistant that understands your computer context without manual screenshots or explanations.
>
> 스크린샷이나 설명 없이 컴퓨터 작업 맥락을 자동으로 이해하는 지능형 LLM 기반 어시스턴트

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

## 🎯 Vision / 비전

Traditional AI assistants require users to:
- Take screenshots manually
- Explain their current context
- Describe what they're working on

**This assistant eliminates all of that.** It automatically knows what you're doing, what programs you're running, and what problems you might be facing.

기존 AI 어시스턴트의 문제점:
- 수동으로 스크린샷을 찍어야 함
- 현재 상황을 일일이 설명해야 함
- 작업 중인 내용을 직접 설명해야 함

**이 어시스턴트는 모든 것을 자동화합니다.** 여러분이 무엇을 하고 있는지, 어떤 프로그램을 실행 중인지, 어떤 문제에 직면했는지 자동으로 파악합니다.

## 🚀 Core Features / 핵심 기능

### 1. 🧠 Hierarchical Context Memory (최우선 기능)
**Video-based Recent Memory + Text-based Long-term Memory**

```
┌─────────────────────────────────────────────────────┐
│  Recent Context (30-60s intervals)                  │
│  최근 컨텍스트 (30~60초 간격)                         │
│                                                     │
│  ┌──────┐  ┌──────┐  ┌──────┐  ┌──────┐           │
│  │Video │  │Video │  │Video │  │Video │           │
│  │ 1min │->│ 1min │->│ 1min │->│ 1min │  (Raw)   │
│  └──────┘  └──────┘  └──────┘  └──────┘           │
└─────────────────────────────────────────────────────┘
                    ↓ (After threshold time)
┌─────────────────────────────────────────────────────┐
│  Long-term Memory                                   │
│  장기 메모리                                          │
│                                                     │
│  "User was debugging Python code in VSCode"        │
│  "Battery was at 45% and charging"                 │
│  "Chrome had 15 tabs open, mainly documentation"   │
│                                                     │
│  (Summarized as text / 텍스트로 요약됨)              │
└─────────────────────────────────────────────────────┘
```

**How it works:**
- Records screen every 30-60 seconds
- Keeps recent recordings as video for high-fidelity context
- Automatically summarizes older recordings into text
- Optimizes storage while maintaining context awareness

**작동 방식:**
- 30~60초마다 화면 녹화
- 최근 녹화본은 비디오로 보관 (고품질 컨텍스트)
- 오래된 녹화본은 자동으로 텍스트 요약
- 저장 공간 최적화 + 컨텍스트 유지

### 2. 💻 System Monitoring
- **Active Applications**: Tracks running programs and their states
- **Battery Status**: Monitors power level and charging state
- **System Resources**: CPU, memory, disk usage
- **Network Status**: Connection state and activity
- **Clipboard History**: Recent copy/paste operations

### 3. 🎤 Multi-modal Interface
- **Voice Input**: Natural conversation with speech recognition
- **Text Input**: Chat-based interaction
- **API Access**: Programmatic integration for automation

### 4. 🤖 Proactive Assistance
Instead of:
```
User: "I'm getting an error" + screenshot + explanation
```

Now:
```
User: "I'm getting an error"
Assistant: "I see the Python ModuleNotFoundError on line 23
of app.py. You're missing the 'requests' package.
Let me install it for you."
```

## 🏗️ Architecture / 아키텍처

```
┌─────────────────────────────────────────────────────────────┐
│                      User Interface Layer                    │
│              Voice Input | Text Chat | API Server            │
└──────────────────────────┬──────────────────────────────────┘
                           │
┌──────────────────────────▼──────────────────────────────────┐
│                   Core AI Engine (LLM)                       │
│            Context Understanding | Decision Making           │
└──────────────────────────┬──────────────────────────────────┘
                           │
    ┌──────────────────────┼──────────────────────┐
    │                      │                      │
┌───▼──────────┐  ┌────────▼────────┐  ┌────────▼──────────┐
│   Context    │  │     System      │  │     Action        │
│   Manager    │  │    Monitor      │  │    Executor       │
│              │  │                 │  │                   │
│ • Video Rec  │  │ • App Tracking  │  │ • MCP Control     │
│ • Summarize  │  │ • Battery Info  │  │ • Task Execution  │
│ • Storage    │  │ • Sys Resources │  │ • API Calls       │
└──────────────┘  └─────────────────┘  └───────────────────┘
```

### Core Modules / 핵심 모듈

1. **Context Manager** (`context_manager/`)
   - Screen recorder
   - Video-to-text summarizer
   - Storage optimizer
   - Context retrieval system

2. **System Monitor** (`system_monitor/`)
   - Application tracker
   - System stats collector
   - Battery monitor
   - Network monitor

3. **AI Engine** (`ai_engine/`)
   - LLM integration
   - Context analyzer
   - Intent recognition
   - Response generator

4. **Interface Layer** (`interface/`)
   - Voice recognition (Speech-to-Text)
   - Text-to-Speech
   - Chat server
   - REST API

5. **Action Executor** (`executor/`)
   - MCP (Model Context Protocol) controller
   - Task automation
   - System integration

## 🛠️ Technology Stack / 기술 스택

### Core Technologies
- **Language**: Python 3.8+
- **LLM Integration**: OpenAI API / Anthropic Claude API / Local LLM
- **Screen Recording**: FFmpeg, mss, Pillow
- **Video Processing**: OpenCV, moviepy
- **Speech**: Whisper (STT), gTTS/Coqui (TTS)

### System Integration
- **OS Access**: psutil, pywin32 (Windows), AppKit (macOS)
- **Automation**: pyautogui, keyboard, mouse
- **API Framework**: FastAPI, WebSocket
- **Storage**: SQLite, Vector DB (chromadb/faiss)

### AI/ML
- **LLM**: langchain, llama-index
- **Vision**: CLIP, BLIP-2 for video understanding
- **Embeddings**: sentence-transformers

## 📋 Installation / 설치

```bash
# Clone repository
git clone https://github.com/yourusername/context-aware-assistant.git
cd context-aware-assistant

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your API keys
```

## ⚙️ Configuration / 설정

```yaml
# config.yaml
context:
  recording_interval: 60  # seconds
  video_retention: 300    # keep last 5 minutes as video
  summarization_model: "gpt-4-vision"

system_monitor:
  poll_interval: 5        # seconds
  track_applications: true
  track_clipboard: true

llm:
  provider: "anthropic"   # openai, anthropic, local
  model: "claude-3-opus"
  api_key: "${ANTHROPIC_API_KEY}"

interface:
  enable_voice: true
  enable_api: true
  api_port: 8080
```

## 🚦 Usage / 사용법

### Start the Assistant
```bash
python -m assistant.main
```

### Voice Interaction
```
You: "Hey assistant, what was I working on an hour ago?"
Assistant: "You were debugging a React component in VSCode.
           The issue was with the useEffect hook causing
           infinite re-renders."
```

### Text Chat
```bash
curl -X POST http://localhost:8080/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What programs are currently running?"}'
```

### API Integration
```python
from assistant_sdk import ContextAssistant

assistant = ContextAssistant()
response = assistant.ask("Can you see what error I'm getting?")
print(response)
```

## 🎯 Use Cases / 사용 사례

### 1. Development Debugging
```
User: "This error doesn't make sense"
Assistant: *analyzes screen* "The error on line 42 is because
           you're trying to access 'user.email' but the user
           object is None. Check your authentication logic."
```

### 2. Learning & Onboarding
```
User: "How do I do this again?"
Assistant: "Based on what you did 2 hours ago, you need to
           run 'npm run build' then 'npm start'. I can see
           you're in the correct directory."
```

### 3. Task Recovery
```
User: "What was I doing before lunch?"
Assistant: "You were writing documentation for the API
           endpoints in docs/api.md. You had completed
           3 out of 7 endpoints."
```

### 4. Proactive Assistance
```
Assistant: "I notice your battery is at 10% and you're not
           plugged in. Also, you have unsaved changes in
           3 files."
```

## 🗺️ Roadmap / 로드맵

See [ROADMAP.md](ROADMAP.md) for detailed development plan.

### Phase 1: Foundation (Weeks 1-4)
- [x] Project setup
- [ ] Screen recording system
- [ ] Basic LLM integration
- [ ] System monitoring

### Phase 2: Core Features (Weeks 5-8)
- [ ] Context summarization
- [ ] Memory management
- [ ] Voice interface
- [ ] API server

### Phase 3: Intelligence (Weeks 9-12)
- [ ] Proactive assistance
- [ ] Intent recognition
- [ ] Task automation
- [ ] MCP integration

### Phase 4: Polish (Weeks 13-16)
- [ ] Performance optimization
- [ ] Security hardening
- [ ] User testing
- [ ] Documentation

## 🔒 Privacy & Security / 프라이버시 & 보안

### Data Handling
- **Local-first**: All recordings stored locally by default
- **Encryption**: Video and text data encrypted at rest
- **Opt-in Cloud**: Optional cloud sync with end-to-end encryption
- **Selective Recording**: Exclude specific apps/windows

### Privacy Controls
```python
# Exclude sensitive applications
assistant.exclude_apps(['Keychain', 'Password Manager'])

# Pause recording
assistant.pause_recording(duration=300)  # 5 minutes

# Delete history
assistant.clear_history(before="2024-01-01")
```

## 🤝 Contributing / 기여하기

We welcome contributions! See [CONTRIBUTING.md](CONTRIBUTING.md).

### Development Setup
```bash
# Install dev dependencies
pip install -r requirements-dev.txt

# Run tests
pytest tests/

# Format code
black .
isort .

# Type checking
mypy assistant/
```

## 📄 License

MIT License - see [LICENSE](LICENSE)

## 🙏 Acknowledgments

- MCP (Model Context Protocol) by Anthropic
- Whisper by OpenAI
- langchain community

## 📞 Contact

- GitHub Issues: [Report bugs or request features](https://github.com/yourusername/context-aware-assistant/issues)
- Email: your.email@example.com

---

**Note**: This is an early-stage project. Features are being actively developed.

**주의**: 이 프로젝트는 초기 단계입니다. 기능들이 활발히 개발 중입니다.
