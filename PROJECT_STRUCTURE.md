# Project Structure
# 프로젝트 구조

```
context-aware-assistant/
├── README.md                      # Main documentation
├── ROADMAP.md                     # Development roadmap
├── LICENSE                        # MIT License
├── .env.example                   # Example environment variables
├── .gitignore                     # Git ignore rules
├── pyproject.toml                 # Project metadata (PEP 518)
├── setup.py                       # Package setup
├── requirements.txt               # Production dependencies
├── requirements-dev.txt           # Development dependencies
│
├── assistant/                     # Main package
│   ├── __init__.py
│   ├── __main__.py                # Entry point: python -m assistant
│   ├── config.py                  # Configuration management
│   ├── main.py                    # Application orchestrator
│   │
│   ├── context_manager/           # 🧠 CORE: Context recording & memory
│   │   ├── __init__.py
│   │   ├── recorder.py            # Screen recording system
│   │   ├── summarizer.py          # Video → Text summarization
│   │   ├── storage.py             # Storage management & optimization
│   │   ├── retrieval.py           # Context search & retrieval
│   │   └── memory.py              # Hierarchical memory manager
│   │
│   ├── system_monitor/            # 💻 System state tracking
│   │   ├── __init__.py
│   │   ├── apps.py                # Application tracking
│   │   ├── battery.py             # Battery monitoring
│   │   ├── resources.py           # CPU, memory, disk
│   │   ├── network.py             # Network monitoring
│   │   └── clipboard.py           # Clipboard history
│   │
│   ├── ai_engine/                 # 🤖 LLM integration & intelligence
│   │   ├── __init__.py
│   │   ├── llm_client.py          # LLM provider abstraction
│   │   ├── prompts.py             # Prompt templates
│   │   ├── analyzer.py            # Context analysis
│   │   ├── intent.py              # Intent recognition
│   │   └── response.py            # Response generation
│   │
│   ├── interface/                 # 🎤 User interaction layer
│   │   ├── __init__.py
│   │   ├── voice/
│   │   │   ├── __init__.py
│   │   │   ├── stt.py             # Speech-to-Text
│   │   │   ├── tts.py             # Text-to-Speech
│   │   │   └── vad.py             # Voice Activity Detection
│   │   ├── chat/
│   │   │   ├── __init__.py
│   │   │   └── cli.py             # CLI chat interface
│   │   └── api/
│   │       ├── __init__.py
│   │       ├── server.py          # FastAPI server
│   │       ├── routes.py          # API routes
│   │       ├── websocket.py       # WebSocket handler
│   │       └── models.py          # Pydantic models
│   │
│   ├── executor/                  # 🔧 Action execution & automation
│   │   ├── __init__.py
│   │   ├── mcp_client.py          # MCP integration
│   │   ├── commands.py            # Command execution
│   │   ├── automation.py          # GUI automation
│   │   └── safety.py              # Safety checks & sandboxing
│   │
│   └── utils/                     # 🛠️ Utilities
│       ├── __init__.py
│       ├── logger.py              # Logging setup
│       ├── crypto.py              # Encryption utilities
│       ├── db.py                  # Database utilities
│       └── exceptions.py          # Custom exceptions
│
├── config/                        # Configuration files
│   ├── config.yaml                # Main configuration
│   ├── logging.yaml               # Logging configuration
│   └── prompts/                   # Prompt templates
│       ├── summarize.txt
│       ├── analyze.txt
│       └── respond.txt
│
├── data/                          # Data directory (gitignored)
│   ├── recordings/                # Video recordings
│   ├── summaries/                 # Text summaries
│   ├── context.db                 # SQLite database
│   └── vectors/                   # Vector embeddings
│
├── tests/                         # Test suite
│   ├── __init__.py
│   ├── conftest.py                # Pytest configuration
│   ├── test_context_manager/
│   │   ├── test_recorder.py
│   │   ├── test_summarizer.py
│   │   └── test_retrieval.py
│   ├── test_system_monitor/
│   │   └── test_apps.py
│   ├── test_ai_engine/
│   │   └── test_llm_client.py
│   └── test_integration/
│       └── test_end_to_end.py
│
├── scripts/                       # Utility scripts
│   ├── setup_dev.sh               # Development setup
│   ├── run_tests.sh               # Test runner
│   ├── benchmark.py               # Performance benchmarking
│   └── migrate_db.py              # Database migrations
│
├── docs/                          # Documentation
│   ├── architecture.md            # Architecture details
│   ├── api_reference.md           # API documentation
│   ├── configuration.md           # Configuration guide
│   ├── privacy.md                 # Privacy & security
│   └── contributing.md            # Contribution guidelines
│
├── examples/                      # Example code
│   ├── basic_usage.py
│   ├── voice_interaction.py
│   ├── api_client.py
│   └── custom_mcp_server/
│
└── docker/                        # Docker configuration
    ├── Dockerfile
    ├── docker-compose.yml
    └── .dockerignore
```

## Core Modules Deep Dive

### 1. Context Manager (`context_manager/`)

**Purpose**: Capture and manage context with hierarchical memory

#### `recorder.py`
```python
class ScreenRecorder:
    """Records screen at configurable intervals"""

    def start_recording(self, interval: int = 60)
    def stop_recording(self)
    def pause_recording(self, duration: int)
    def exclude_window(self, window_title: str)
    def get_latest_recording(self) -> VideoClip
```

#### `summarizer.py`
```python
class VideoSummarizer:
    """Converts videos to text summaries using vision LLM"""

    def summarize_video(self, video_path: str) -> Summary
    def extract_key_frames(self, video_path: str) -> List[Frame]
    def batch_summarize(self, videos: List[str]) -> List[Summary]
```

#### `memory.py`
```python
class MemoryManager:
    """Manages hierarchical context memory"""

    def get_recent_context(self, minutes: int = 5) -> List[VideoClip]
    def get_medium_context(self, hours: int = 1) -> List[Summary]
    def get_long_term_context(self, days: int = 7) -> List[Summary]
    def search_context(self, query: str, limit: int = 5) -> List[Context]
```

### 2. System Monitor (`system_monitor/`)

**Purpose**: Track system state and user activities

#### `apps.py`
```python
class ApplicationTracker:
    """Tracks running applications and active windows"""

    def get_running_apps(self) -> List[Application]
    def get_active_window(self) -> Window
    def on_app_launch(self, callback: Callable)
    def on_app_close(self, callback: Callable)
    def on_window_change(self, callback: Callable)
```

#### `battery.py`
```python
class BatteryMonitor:
    """Monitors battery status"""

    def get_battery_level(self) -> int
    def is_charging(self) -> bool
    def get_time_remaining(self) -> Optional[int]
    def on_low_battery(self, callback: Callable, threshold: int = 20)
```

### 3. AI Engine (`ai_engine/`)

**Purpose**: LLM integration and intelligent decision making

#### `llm_client.py`
```python
class LLMClient:
    """Abstract LLM provider interface"""

    def complete(self, prompt: str, **kwargs) -> str
    def complete_with_vision(self, prompt: str, image: Image, **kwargs) -> str
    def stream_complete(self, prompt: str, **kwargs) -> Iterator[str]
    def embed(self, text: str) -> List[float]

class OpenAIClient(LLMClient):
    """OpenAI implementation"""

class AnthropicClient(LLMClient):
    """Anthropic Claude implementation"""

class LocalLLMClient(LLMClient):
    """Local model implementation"""
```

#### `analyzer.py`
```python
class ContextAnalyzer:
    """Analyzes context and extracts insights"""

    def analyze_screen(self, image: Image, system_state: SystemState) -> Analysis
    def detect_errors(self, context: Context) -> List[Error]
    def identify_task(self, context: Context) -> Task
    def find_patterns(self, history: List[Context]) -> List[Pattern]
```

### 4. Interface (`interface/`)

**Purpose**: Multiple interaction modalities

#### `voice/stt.py`
```python
class SpeechToText:
    """Converts speech to text"""

    def transcribe(self, audio: AudioData) -> str
    def transcribe_stream(self, audio_stream: Iterator[AudioData]) -> Iterator[str]
    def detect_wake_word(self, audio: AudioData) -> bool
```

#### `api/server.py`
```python
# FastAPI server
@app.post("/chat")
async def chat(message: ChatMessage) -> ChatResponse:
    """Send a text message to assistant"""

@app.get("/context")
async def get_context(minutes: int = 5) -> ContextResponse:
    """Get recent context"""

@app.post("/record/pause")
async def pause_recording(duration: int) -> StatusResponse:
    """Pause recording for specified duration"""
```

### 5. Executor (`executor/`)

**Purpose**: Execute actions on behalf of user

#### `mcp_client.py`
```python
class MCPClient:
    """MCP (Model Context Protocol) client"""

    def discover_servers(self) -> List[MCPServer]
    def list_tools(self, server: MCPServer) -> List[Tool]
    def call_tool(self, tool: Tool, params: Dict) -> Result
    def stream_tool_call(self, tool: Tool, params: Dict) -> Iterator[Event]
```

#### `automation.py`
```python
class GUIAutomation:
    """GUI automation capabilities"""

    def click(self, x: int, y: int)
    def type_text(self, text: str)
    def press_key(self, key: str)
    def find_element(self, description: str) -> Optional[Element]
```

## Configuration Files

### `config.yaml`
```yaml
context:
  recording_interval: 60          # seconds between recordings
  video_retention: 300            # seconds to keep as video
  frame_rate: 1                   # fps for recordings
  compression: "h264"             # video codec
  storage_limit_gb: 10            # max storage for recordings

system_monitor:
  poll_interval: 5                # seconds between system checks
  track_applications: true
  track_clipboard: true
  clipboard_history_size: 100

llm:
  provider: "anthropic"           # openai, anthropic, local
  model: "claude-3-opus-20240229"
  api_key: "${ANTHROPIC_API_KEY}"
  temperature: 0.7
  max_tokens: 2000

voice:
  enabled: true
  stt_provider: "whisper"         # whisper, google, azure
  tts_provider: "coqui"           # coqui, gtts, elevenlabs
  wake_word: "hey assistant"
  language: "en"

api:
  enabled: true
  host: "127.0.0.1"
  port: 8080
  cors_origins: ["http://localhost:3000"]

privacy:
  encrypt_at_rest: true
  excluded_apps: []               # apps to exclude from recording
  auto_pause_apps: []             # apps that pause recording
  retention_days: 30              # days to keep context

performance:
  max_concurrent_summaries: 3
  cache_summaries: true
  use_gpu: true                   # for video processing
```

### `.env.example`
```bash
# LLM API Keys
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...

# Optional: Third-party services
ELEVENLABS_API_KEY=...
GOOGLE_CLOUD_KEY_PATH=...

# Security
ENCRYPTION_KEY=...              # Auto-generated if not set
API_SECRET_KEY=...              # For API authentication

# Paths
DATA_DIR=./data
LOG_DIR=./logs
```

## Database Schema

### SQLite Schema (`context.db`)

```sql
-- Video recordings
CREATE TABLE recordings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    path TEXT NOT NULL,
    start_time TIMESTAMP NOT NULL,
    end_time TIMESTAMP NOT NULL,
    duration INTEGER NOT NULL,
    file_size INTEGER NOT NULL,
    is_summarized BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Text summaries
CREATE TABLE summaries (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    recording_id INTEGER REFERENCES recordings(id),
    summary TEXT NOT NULL,
    metadata JSON,  -- Apps, battery, etc.
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- System state logs
CREATE TABLE system_states (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TIMESTAMP NOT NULL,
    active_app TEXT,
    window_title TEXT,
    battery_level INTEGER,
    is_charging BOOLEAN,
    cpu_usage REAL,
    memory_usage REAL,
    metadata JSON
);

-- Conversation history
CREATE TABLE conversations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_message TEXT NOT NULL,
    assistant_response TEXT NOT NULL,
    context_ids TEXT,  -- JSON array of context IDs used
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- User preferences
CREATE TABLE preferences (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Indexes
CREATE INDEX idx_recordings_time ON recordings(start_time, end_time);
CREATE INDEX idx_summaries_recording ON summaries(recording_id);
CREATE INDEX idx_system_states_time ON system_states(timestamp);
CREATE INDEX idx_conversations_time ON conversations(timestamp);
```

## Next Steps

1. Set up the directory structure
2. Create skeleton files with docstrings
3. Implement Phase 1 Week 1 tasks
4. Set up testing framework
5. Begin development!

See ROADMAP.md for detailed implementation timeline.
