from dotenv import load_dotenv

import os


load_dotenv()


APP_NAME = os.getenv(
    "APP_NAME",
    "QA Intelligence Platform"
)

APP_VERSION = os.getenv(
    "APP_VERSION",
    "1.0.0"
)


OLLAMA_MODEL = os.getenv(
    "OLLAMA_MODEL",
    "qwen3:8b"
)

OLLAMA_BASE_URL = os.getenv(
    "OLLAMA_BASE_URL",
    "http://localhost:11434/v1"
)


LOG_LEVEL = os.getenv(
    "LOG_LEVEL",
    "INFO"
)