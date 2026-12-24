import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../core")))

from response_normalizer import extract_reply
from context_manager import ContextManager
from voice_provider import VoiceProvider


def test_extract_reply_valid_json():
    raw = '{"reply": "Sleды vedut v port.", "emotion": "serious"}'
    reply, emotion = extract_reply(raw)
    assert reply == "Sleды vedut v port."
    assert emotion == "serious"


def test_extract_reply_fallback_regex():
    broken_json = 'Here is response: {"reply": "Warning!", "emotion": '
    reply, emotion = extract_reply(broken_json)
    assert reply == "Warning!"
    assert emotion == "neutral"


def test_context_manager_summarization_trigger():
    ctx = ContextManager(system_prompt="System", api_key="")
    for i in range(8):
        ctx.add_exchange(f"Question {i}", f"Answer {i}")
    assert len(ctx.history) == 8
    assert len(ctx.summary) > 0
    messages = ctx.build_messages()
    assert messages[0]["role"] == "system"
    assert "[Summary]:" in messages[1]["content"]


def test_voice_provider_md5_hash_consistency():
    vp = VoiceProvider(api_key="")
    h1 = vp.get_cache_key("Hello, Detective!")
    h2 = vp.get_cache_key("Hello, Detective!")
    h3 = vp.get_cache_key("Another phrase")
    assert h1 == h2
    assert h1 != h3
