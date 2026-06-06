"""Conversation handler."""
import logging
from typing import Optional

from .OvyonOS import OvyonOS

_LOGGER = logging.getLogger(__name__)


class Conversation:
    """Conversation handler."""

    def __init__(self, OvyonOS: OvyonOS) -> None:
        """Initialize conversation processing."""
        self.OvyonOS: OvyonOS = OvyonOS

    def process(self, text: str) -> Optional[str]:
        """Process Speech to Text."""
        answer = self.OvyonOS.send_conversation(text)

        if not answer:
            _LOGGER.error("Failed processing conversation")
            return None
        conversation = answer["speech"]["plain"]["speech"]

        _LOGGER.info("Conversation answer: %s", conversation)
        return conversation
