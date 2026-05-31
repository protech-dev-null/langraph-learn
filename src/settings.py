from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


current_file = Path(__file__).resolve()

BASE_DIR = current_file.parent.parent

class Settings(BaseSettings):

    LANGSMITH_TRACING: bool
    LANGSMITH_ENDPOINT: str
    LANGSMITH_API_KEY: str
    LANGSMITH_PROJECT: str
    PROXY_API_KEY: str
    OPENROUTER_API_KEY: str

    model_config = SettingsConfigDict(env_file=BASE_DIR / '.env', env_file_encoding='utf-8')
