import os
from dotenv import load_dotenv

load_dotenv()

# OpenAI Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = "gpt-3.5-turbo"

# Database Configuration
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///:memory:")

# Application Configuration
APP_TITLE = "LLM Knowledge Extractor"
APP_VERSION = "1.0.0"