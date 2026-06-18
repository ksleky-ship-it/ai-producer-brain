"""Configuration settings for AI Producer Brain."""

from functools import lru_cache
from typing import Optional

from pydantic_settings import BaseSettings


class DatabaseSettings(BaseSettings):
    """Database configuration."""

    url: str = "postgresql://producer:password@localhost:5432/ai_producer_brain"
    echo: bool = False
    pool_size: int = 20
    max_overflow: int = 10
    pool_recycle: int = 3600

    class Config:
        """Pydantic config."""

        env_prefix = "DATABASE_"


class RedisSettings(BaseSettings):
    """Redis configuration."""

    url: str = "redis://localhost:6379/0"
    encoding: str = "utf-8"
    decode_responses: bool = True
    socket_keepalive: bool = True
    socket_keepalive_options: dict = {}

    class Config:
        """Pydantic config."""

        env_prefix = "REDIS_"


class RabbitMQSettings(BaseSettings):
    """RabbitMQ configuration."""

    url: str = "amqp://guest:guest@localhost:5672/"
    queue_prefix: str = "producer_brain"
    max_retries: int = 3
    retry_delay: int = 5

    class Config:
        """Pydantic config."""

        env_prefix = "RABBITMQ_"


class LLMServiceSettings(BaseSettings):
    """LLM Service configuration."""

    url: str = "http://localhost:11434"
    model: str = "neural-chat"
    timeout: int = 300
    max_tokens: int = 4096
    temperature: float = 0.7
    top_p: float = 0.9
    top_k: int = 40

    class Config:
        """Pydantic config."""

        env_prefix = "LLM_"


class ChromaDBSettings(BaseSettings):
    """ChromaDB configuration."""

    url: str = "http://localhost:8001"
    collection_name: str = "producer_knowledge"
    embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"
    similarity_threshold: float = 0.7

    class Config:
        """Pydantic config."""

        env_prefix = "CHROMADB_"


class AudioSettings(BaseSettings):
    """Audio processing configuration."""

    demucs_model: str = "htdemucs"
    musicgen_model: str = "facebook/musicgen-medium"
    rvc_voice_model: Optional[str] = None
    xtts_model: str = "tts_models/en/glow-tts/glow-tts"
    sample_rate: int = 44100
    bit_depth: int = 16
    channels: int = 2

    class Config:
        """Pydantic config."""

        env_prefix = "AUDIO_"


class GPUSettings(BaseSettings):
    """GPU configuration."""

    device: int = 0
    use_gpu: bool = True
    memory_fraction: float = 0.8
    mixed_precision: bool = True
    max_batch_size: int = 16

    class Config:
        """Pydantic config."""

        env_prefix = "GPU_"


class StorageSettings(BaseSettings):
    """Storage configuration."""

    type: str = "local"  # local, s3, gcs
    path: str = "/data/projects"
    s3_bucket: Optional[str] = None
    s3_region: str = "us-east-1"
    gcs_bucket: Optional[str] = None

    class Config:
        """Pydantic config."""

        env_prefix = "STORAGE_"


class SecuritySettings(BaseSettings):
    """Security configuration."""

    secret_key: str = "your-secret-key-here-change-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    refresh_token_expire_days: int = 7
    cors_origins: list = ["http://localhost:3000", "http://localhost:8000"]

    class Config:
        """Pydantic config."""

        env_prefix = "SECURITY_"


class LoggingSettings(BaseSettings):
    """Logging configuration."""

    level: str = "INFO"
    format: str = "json"
    file: str = "logs/app.log"
    max_bytes: int = 10485760  # 10MB
    backup_count: int = 10
    retention_days: int = 30

    class Config:
        """Pydantic config."""

        env_prefix = "LOG_"


class MonitoringSettings(BaseSettings):
    """Monitoring configuration."""

    sentry_dsn: Optional[str] = None
    prometheus_port: int = 9090
    grafana_url: str = "http://localhost:3000"
    jaeger_url: str = "http://localhost:6831"
    enable_tracing: bool = True

    class Config:
        """Pydantic config."""

        env_prefix = "MONITORING_"


class APISettings(BaseSettings):
    """API configuration."""

    host: str = "0.0.0.0"
    port: int = 8000
    prefix: str = "/api/v1"
    title: str = "AI Producer Brain"
    version: str = "1.0.0"
    description: str = "Multi-agent AI system for music production"

    class Config:
        """Pydantic config."""

        env_prefix = "API_"


class Settings(BaseSettings):
    """Root settings class combining all configurations."""

    app_name: str = "ai-producer-brain"
    app_version: str = "1.0.0"
    environment: str = "development"
    debug: bool = True

    # Sub-settings
    database: DatabaseSettings = DatabaseSettings()
    redis: RedisSettings = RedisSettings()
    rabbitmq: RabbitMQSettings = RabbitMQSettings()
    llm: LLMServiceSettings = LLMServiceSettings()
    chromadb: ChromaDBSettings = ChromaDBSettings()
    audio: AudioSettings = AudioSettings()
    gpu: GPUSettings = GPUSettings()
    storage: StorageSettings = StorageSettings()
    security: SecuritySettings = SecuritySettings()
    logging: LoggingSettings = LoggingSettings()
    monitoring: MonitoringSettings = MonitoringSettings()
    api: APISettings = APISettings()

    class Config:
        """Pydantic config."""

        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


@lru_cache()
def get_settings() -> Settings:
    """Get settings singleton.

    Returns:
        Settings instance
    """
    return Settings()
