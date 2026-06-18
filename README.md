# AI Producer Brain 🎵🧠

A sophisticated multi-agent AI system for autonomous music production. Combines cutting-edge LLMs, music generation models, and audio processing to create professional-quality music from concept to release.

## 🌟 Features

- **Multi-Agent Architecture**: Specialized agents for composition, arrangement, mixing, mastering, and more
- **LLM Integration**: Context-aware decision making with Ollama/local LLMs
- **Music Generation**: State-of-the-art music synthesis with MusicGen
- **Voice Synthesis**: Natural voice generation with XTTS and RVC
- **Audio Processing**: Advanced stem separation with Demucs
- **RAG System**: Knowledge-base retrieval for music theory and production techniques
- **Memory System**: Short-term and long-term memory for continuous learning
- **Evaluation Framework**: Comprehensive quality metrics and commercial viability scoring
- **Production Ready**: Docker containerization, monitoring, CI/CD pipelines

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────┐
│                    API Layer                         │
│              (FastAPI REST/WebSocket)                │
└────────────────┬────────────────────────────────────┘
                 │
        ┌────────▼────────┐
        │   Orchestrator  │
        │   (Task Router) │
        └────────���────────┘
                 │
    ┌────────────┼────────────┐
    │            │            │
    ▼            ▼            ▼
┌────────┐ ┌────────┐ ┌────────┐
│  LLM   │ │  RAG   │ │ Memory │
│Service │ │Service │ │Service │
└────────┘ └────────┘ └────────┘
    │            │            │
    └────────────┼────────────┘
                 │
        ┌────────▼────────┐
        │   Multi-Agent   │
        │    System       │
        └─────────────────┘
```

## 📦 Requirements

- Python 3.10+
- Docker & Docker Compose
- 16GB+ RAM (32GB recommended)
- GPU with CUDA support (optional but recommended)

## 🚀 Quick Start

### Using Docker (Recommended)

```bash
# Clone repository
git clone https://github.com/ksleky-ship-it/ai-producer-brain.git
cd ai-producer-brain

# Copy environment file
cp .env.example .env

# Start all services
docker-compose up -d

# Check status
docker-compose ps
```

### Local Development

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -e ".[dev,gpu,audio,ml]"

# Start services
docker-compose up -d postgres redis rabbitmq

# Run migrations
alembic upgrade head

# Start orchestrator
python -m src.services.orchestrator.main
```

## 📚 Documentation

- [Architecture Guide](docs/architecture.md)
- [Setup Guide](docs/setup_guide.md)
- [API Reference](docs/api_reference.md)
- [Agent Protocol](docs/agent_protocol.md)
- [Memory System](docs/memory_system.md)
- [Deployment](docs/deployment.md)

## 🤖 Agents

### Available Agents

| Agent | Role | Skills |
|-------|------|--------|
| **Producer** | Master orchestrator | Strategic planning, decision making |
| **Composer** | Music creation | Harmony, melody, chord generation |
| **Arranger** | Orchestration | Instrumentation, arrangement patterns |
| **Lyricist** | Songwriting | Rhyme schemes, storytelling |
| **Singer** | Vocal production | Expression, emotion, delivery |
| **Sound Designer** | Texture creation | Ambience, sound effects |
| **Mixer** | Audio mixing | EQ, compression, effects chains |
| **Mastering** | Final delivery | Loudness optimization, mastering |
| **A&R** | Quality assurance | Hit potential, audience fit |
| **Market Research** | Trend analysis | Genre tracking, market insights |
| **Release Manager** | Distribution | Publishing, metadata management |

## 🔧 API Endpoints

### Projects
```
POST   /api/v1/projects           - Create new project
GET    /api/v1/projects            - List projects
GET    /api/v1/projects/{id}       - Get project details
PUT    /api/v1/projects/{id}       - Update project
DELETE /api/v1/projects/{id}       - Delete project
```

### Tasks
```
POST   /api/v1/tasks              - Create new task
GET    /api/v1/tasks              - List tasks
GET    /api/v1/tasks/{id}         - Get task details
WS     /api/v1/tasks/{id}/stream  - Stream task updates
```

### Agents
```
GET    /api/v1/agents             - List available agents
GET    /api/v1/agents/{name}      - Get agent details
POST   /api/v1/agents/{name}/run  - Execute agent
```

## 📊 Monitoring

- **Prometheus**: Metrics collection (http://localhost:9090)
- **Grafana**: Visualization (http://localhost:3000)
- **Jaeger**: Distributed tracing (http://localhost:16686)

## 🧪 Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src

# Run specific category
pytest -m unit
pytest -m integration
```

## 📝 Configuration

See `.env.example` for all available configuration options.

Key configurations:
- `ENVIRONMENT`: development, staging, production
- `LOG_LEVEL`: DEBUG, INFO, WARNING, ERROR
- `GPU_DEVICE`: GPU device index (0, 1, etc.)
- `USE_GPU`: Enable/disable GPU acceleration

## 🐛 Troubleshooting

### Common Issues

**Services won't start**
```bash
# Check Docker resources
docker system df

# Rebuild images
docker-compose build --no-cache

# Check logs
docker-compose logs -f
```

**Memory issues**
```bash
# Increase GPU memory fraction in .env
GPU_MEMORY_FRACTION=0.6
```

**Port conflicts**
```bash
# Check used ports
lsof -i :8000

# Use different port in .env
API_PORT=8001
```

## 📞 Support

- Open an issue: [GitHub Issues](https://github.com/ksleky-ship-it/ai-producer-brain/issues)
- Discussions: [GitHub Discussions](https://github.com/ksleky-ship-it/ai-producer-brain/discussions)

## 📄 License

MIT License - see [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Music generation powered by [Meta's MusicGen](https://github.com/facebookresearch/audiocraft)
- Voice synthesis by [Coqui TTS](https://github.com/coqui-ai/TTS)
- Stem separation with [Demucs](https://github.com/facebookresearch/demucs)
- LLM inference via [Ollama](https://ollama.ai)

## 🔗 Links

- [GitHub Repository](https://github.com/ksleky-ship-it/ai-producer-brain)
- [Documentation](docs/)
- [Issues](https://github.com/ksleky-ship-it/ai-producer-brain/issues)
