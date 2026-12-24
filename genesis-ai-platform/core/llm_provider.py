import time
import logging
from config import OPENAI_API_KEY

logger = logging.getLogger(__name__)


class OpenAIProvider:
    """Провайдер для работы с OpenAI API с экспоненциальной повторной попыткой при rate limiting."""

    def __init__(self, api_key: str = OPENAI_API_KEY):
        self.api_key = api_key

    def generate(self, messages: list, max_retries: int = 3) -> str:
        if not self.api_key:
            return '{"reply": "[Demo-режим без API-ключа] Я осмотрел периметр, следы ведут к старому доку.", "emotion": "serious"}'

        import openai
        openai.api_key = self.api_key

        for attempt in range(max_retries):
            try:
                resp = openai.ChatCompletion.create(
                    model="gpt-4o-mini",
                    messages=messages,
                    temperature=0.8,
                    max_tokens=150,
                    response_format={"type": "json_object"},
                )
                return resp.choices[0].message.content.strip()
            except Exception as e:
                logger.error(f"LLM error (attempt {attempt + 1}): {e}")
                if attempt == max_retries - 1:
                    raise
                time.sleep(2 ** attempt)
        return '{"reply": "Ошибка генерации ответа.", "emotion": "neutral"}'
