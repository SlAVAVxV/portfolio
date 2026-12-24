import logging
from config import OPENAI_API_KEY

logger = logging.getLogger(__name__)


class ContextManager:
    """Менеджер контекста диалога с автоматической фоновой суммаризацией истории."""

    MAX_MESSAGES = 12

    def __init__(self, system_prompt: str, api_key: str = OPENAI_API_KEY):
        self.system_prompt = system_prompt
        self.api_key = api_key
        self.history = []
        self.summary = ""

    def _summarize(self, msgs: list) -> str:
        if not self.api_key:
            topics = [m["content"][:40] for m in msgs if m["role"] == "user"]
            return "Краткая сводка прошлых реплик: " + "; ".join(topics)

        import openai
        openai.api_key = self.api_key
        prompt = "Summarize concisely:\n" + "\n".join(f"{m['role']}: {m['content']}" for m in msgs)
        try:
            resp = openai.ChatCompletion.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=100,
                temperature=0.5,
            )
            return resp.choices[0].message.content.strip()
        except Exception as e:
            logger.error(f"Summary error: {e}")
            return ""

    def add_exchange(self, user: str, assistant: str) -> None:
        self.history.append({"role": "user", "content": user})
        self.history.append({"role": "assistant", "content": assistant})

        if len(self.history) > self.MAX_MESSAGES:
            old = self.history[:-6]
            self.summary = self._summarize(old)
            self.history = self.history[-6:]

    def build_messages(self) -> list:
        msgs = [{"role": "system", "content": self.system_prompt}]
        if self.summary:
            msgs.append({"role": "system", "content": f"[Summary]: {self.summary}"})
        msgs.extend(self.history)
        return msgs
