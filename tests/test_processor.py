"""Тесты текста уведомлений о сообщениях покупателей."""

from __future__ import annotations

import re

from funpay.models import ChatMessage
from funpay.processor import message_notification, truncate_text


def test_notification_contains_nickname_text_time_and_link() -> None:
    message = ChatMessage(
        id=10,
        chat_id="users-1-2",
        author_id=2,
        author_name="BUYER",
        text="Здравствуйте!",
        is_system=False,
        is_self=False,
    )
    text = message_notification(message, now=1764800000.0)
    assert "BUYER" in text
    assert "Здравствуйте!" in text
    assert "https://funpay.com/chat/?node=users-1-2" in text
    assert re.search(r"🕒 \d{2}\.\d{2}\.\d{4} \d{2}:\d{2}", text)


def test_long_message_is_truncated() -> None:
    message = ChatMessage(
        id=11,
        chat_id="users-1-2",
        author_id=2,
        author_name="BUYER",
        text="а" * 900,
        is_system=False,
        is_self=False,
    )
    text = message_notification(message, now=1764800000.0)
    body = text.splitlines()[1]
    assert len(body) <= 500
    assert body.endswith("…")


def test_truncate_keeps_short_text_unchanged() -> None:
    assert truncate_text("коротко") == "коротко"
