import requests
from llm.base import BaseSummarizer


class OpenRouterSummarizer(BaseSummarizer):

    def __init__(self, api_key: str, model: str):
        if not api_key:
            raise ValueError("OPENROUTER_API_KEY is not set")

        self.api_key = api_key
        self.model = model
        self.url = "https://openrouter.ai/api/v1/chat/completions"

        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

    def summarize(self, text: str) -> str:
        prompt = f"""
        Ты аналитик. Сделай краткое, структурированное саммари текста.
        Выдели основные идеи, ключевые факты и выводы.
        Пиши на русском.
        Текст:
        {text}
        """

        data = {
            "model": self.model,
            "messages": [
                {"role": "user", "content": prompt}
            ]
        }

        response = requests.post(self.url, headers=self.headers, json=data)
        response.raise_for_status()

        return response.json()["choices"][0]["message"]["content"]