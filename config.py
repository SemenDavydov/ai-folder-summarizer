import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass
class Settings:
    input_folder: str = "documents"
    output_file: str = "final_summary.txt"
    chunk_size: int = 3000
    model_name: str = "openrouter/auto"
    openrouter_api_key: str = os.getenv("OPENROUTER_API_KEY")


settings = Settings()
