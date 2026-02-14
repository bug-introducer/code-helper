import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass(frozen=True)
class Config:
    api_key: str = os.getenv("OPENROUTER_API_KEY")
    base_url: str = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")
    model_name: str = os.getenv("OPENROUTER_MODEL_NAME", "anthropic/claude-3.5-sonnet")

    def validate(self):
        if not self.api_key:
            raise RuntimeError("OPENROUTER_API_KEY is not set in environment variables.")

config = Config()
