import hashlib
import os
import logging
from config import ELEVENLABS_API_KEY

logger = logging.getLogger(__name__)


class VoiceProvider:
    """Провайдер для синтеза речи через ElevenLabs API с MD5-кэшированием MP3-файлов."""

    def __init__(self, voice_id: str = "21m00Tcm4Tlvdq8ikwAM", api_key: str = ELEVENLABS_API_KEY):
        self.voice_id = voice_id
        self.api_key = api_key
        self.cache = {}

    def get_cache_key(self, text: str) -> str:
        return hashlib.md5(text.encode("utf-8")).hexdigest()

    def synthesize(self, text: str) -> str | None:
        if not self.api_key:
            logger.info("ELEVENLABS_API_KEY не задан — озвучка пропущена (demo-режим).")
            return None

        import elevenlabs
        elevenlabs.set_api_key(self.api_key)

        h = self.get_cache_key(text)
        if h in self.cache and os.path.exists(self.cache[h]):
            return self.cache[h]

        audio = elevenlabs.generate(
            text=text,
            voice=self.voice_id,
            model="eleven_multilingual_v2",
        )
        fname = f"audio_{h}.mp3"
        with open(fname, "wb") as f:
            f.write(audio)
        self.cache[h] = fname
        return fname
