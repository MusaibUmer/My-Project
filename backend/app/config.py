"""Application Configuration and Settings"""

from typing import List, Optional
from pydantic_settings import BaseSettings
from functools import lru_cache
import os


class Settings(BaseSettings):
    """Application settings from environment variables"""

    # Application
    APP_NAME: str = "JARVIS AI"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    LOG_LEVEL: str = "INFO"

    # Database
    DATABASE_URL: str = "sqlite:///./jarvis.db"
    DATABASE_ECHO: bool = False

    # JWT & Security
    SECRET_KEY: str = "your-secret-key-here"
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRATION_HOURS: int = 24

    # CORS
    ALLOWED_ORIGINS: List[str] = [
        "http://localhost:5173",
        "http://localhost:3000",
        "http://localhost:8000",
    ]

    # Ollama
    OLLAMA_API_URL: str = "http://localhost:11434"
    OLLAMA_MODEL: str = "llama3"
    OLLAMA_TIMEOUT: int = 300

    # Voice
    WAKE_WORD: str = "hey jarvis"
    WAKE_WORD_SENSITIVITY: float = 0.5
    MICROPHONE_INDEX: int = 0
    SAMPLE_RATE: int = 44100
    CHUNK_SIZE: int = 1024

    # Features
    ENABLE_VOICE: bool = True
    ENABLE_DESKTOP_CONTROL: bool = True
    ENABLE_BROWSER_AUTOMATION: bool = True
    ENABLE_FILE_MANAGEMENT: bool = True

    # LLM
    LLM_TEMPERATURE: float = 0.7
    LLM_TOP_P: float = 0.9
    LLM_MAX_TOKENS: int = 2048
    LLM_TIMEOUT: int = 300

    # Limits
    MAX_COMMAND_HISTORY: int = 1000
    MAX_CONVERSATION_LENGTH: int = 100
    MAX_MEMORY_ITEMS: int = 10000
    COMMAND_TIMEOUT: int = 30

    class Config:
        env_file = ".env"
        case_sensitive = True


@lru_cache()
def get_settings() -> Settings:
    """Get application settings (cached)

    Returns:
        Settings: Application configuration object
    """
    return Settings()


# Allowed commands for security
ALLOWED_COMMANDS = {
    # Applications
    "open_chrome",
    "open_edge",
    "open_vscode",
    "open_notepad",
    "open_calculator",
    "open_file_explorer",
    "open_settings",
    "open_terminal",
    # System
    "shutdown",
    "restart",
    "lock_screen",
    "sleep",
    "volume_up",
    "volume_down",
    "mute",
    "unmute",
    "brightness_up",
    "brightness_down",
    # Media
    "take_screenshot",
    "start_recording",
    "stop_recording",
    "play_pause",
    "next_track",
    "previous_track",
    # Web
    "google_search",
    "youtube_search",
    "open_website",
    # Files
    "create_folder",
    "create_file",
    "delete_file",
    "move_file",
    "rename_file",
    "search_files",
    # Chat
    "chat",
    "get_history",
    "clear_history",
}
