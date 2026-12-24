import logging
from llm_provider import OpenAIProvider
from voice_provider import VoiceProvider
from context_manager import ContextManager
from response_normalizer import extract_reply

logging.basicConfig(level=logging.INFO)

SYSTEM_PROMPT = (
    'You are Detective Roy in a noir interactive story. '
    'Respond in JSON format: {"reply": "...", "emotion": "..."}'
)


class Session:
    """Основной класс сессии диалога, объединяющий все модули ядра Genesis."""

    def __init__(self):
        self.gpt = OpenAIProvider()
        self.voice = VoiceProvider()
        self.ctx = ContextManager(SYSTEM_PROMPT)

    def run(self):
        print("\n=== GENESIS: Interactive Noir (введите 'exit' для выхода) ===")
        while True:
            user = input("You: ")
            if user.lower() in ("quit", "exit"):
                break
            msgs = self.ctx.build_messages() + [{"role": "user", "content": user}]
            raw = self.gpt.generate(msgs)
            reply, emotion = extract_reply(raw)
            print(f"Detective Roy ({emotion}): {reply}")
            self.ctx.add_exchange(user, reply)
            audio_path = self.voice.synthesize(reply)
            if audio_path:
                from playsound import playsound
                playsound(audio_path)
