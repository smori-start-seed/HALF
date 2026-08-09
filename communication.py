""" communication.py
HALF 3.0: Communication Module
Implements message passing between cells and clusters.
"""

from constants import MESSAGE_COST, MESSAGE_DECAY
import random
import json

class Message:
    """
    A message that can be sent between cells or clusters.
    """

    def __init__(self, sender, content, message_type="info", ttl=10, receiver=None):
        self.sender = sender
        self.content = content
        self.type = message_type
        self.ttl = ttl
        self.receiver = receiver
        self.strength = 1.0
        self.timestamp = None

    def decay(self):
        """Decay the message strength over time."""
        self.ttl -= 1
        self.strength *= MESSAGE_DECAY
        return self.ttl <= 0

    def to_dict(self):
        """Convert message to dictionary for serialization."""
        return {
            'sender': self.sender,
            'content': self.content,
            'type': self.type,
            'ttl': self.ttl,
            'receiver': self.receiver,
            'strength': self.strength
        }

    @classmethod
    def from_dict(cls, data):
        """Create a message from a dictionary."""
        msg = cls(data['sender'], data['content'], data['type'], data['ttl'], data.get('receiver'))
        msg.strength = data['strength']
        return msg

class CommunicationNetwork:
    """
    Manages communication between cells and clusters in the Colorverse.
    """

    def __init__(self):
        self.messages = []
        self.message_history = []
        self.max_messages = 100

    def send_message(self, sender, receiver, content, message_type="info"):
        """
        Send a message from sender to receiver.
        """
        msg = Message(sender, content, message_type, receiver=receiver)
        msg.timestamp = len(self.message_history)
        self.messages.append(msg)
        self.message_history.append(msg.to_dict())
        if len(self.messages) > self.max_messages:
            self.messages.pop(0)
        return msg

    def process_messages(self):
        """
        Process all messages in the queue:
        - Deliver to receivers
        - Apply decay
        - Remove expired messages
        """
        self.messages = [msg for msg in self.messages if not msg.decay()]

    def get_messages_for(self, receiver):
        """Get all messages addressed to a specific receiver."""
        return [msg for msg in self.messages if msg.receiver == receiver]

    def broadcast(self, sender, content, message_type="info"):
        """Broadcast a message to all cells/clusters."""
        return self.send_message(sender, "BROADCAST", content, message_type)

    def clear(self):
        """Clear all messages."""
        self.messages = []
        self.message_history = []

    def get_stats(self):
        """Get communication statistics."""
        return {
            'active_messages': len(self.messages),
            'total_messages': len(self.message_history),
            'message_types': {
                msg_type: sum(1 for m in self.message_history if m['type'] == msg_type)
                for msg_type in set(m['type'] for m in self.message_history)
            }
        }
