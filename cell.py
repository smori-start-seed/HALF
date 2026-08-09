""" cell.py  
HALF 3.0: Cell Module
Cells are the fundamental units of HALF, now with:
- Information carrying
- Emotions
- Memory
- Energy metabolism
- Communication capabilities

"""

from constants import (
    INACTIVE, ACTIVE, NORMAL_CELL_TYPE, RADICAL_CELL_TYPE, CLUSTER_CELL_TYPE,
    ATTRACTIVENESS_FACTOR, RADICAL_ENERGY_BOOST, RADICAL_DECAY, RADICAL_LIFESPAN,
    RADICAL_ACTIVATION_THRESHOLD, FUSION_PROBABILITY, ENERGY_CONSUMPTION_RATE
)
from emotions import EmotionSystem
from memory import Memory
import random

class Cell:
    """
    A cell in the Colorverse that can:
    - Carry information
    - Have emotions
    - Remember past events
    - Consume and produce energy
    - Communicate with other cells
    """

    def __init__(self, x=None, y=None):
        self.x = x
        self.y = y
        self.state = INACTIVE
        self.energy = random.uniform(0.3, 0.7)
        self.info = []
        self.attractiveness = 0.0
        self.type = NORMAL_CELL_TYPE
        self.age = 0
        self.cluster_id = None
        self.memory = Memory(memory_type="short_term")
        self.emotions = EmotionSystem()
        self.messages = []

    def update_attractiveness(self):
        """Update attractiveness based on the amount of information carried."""
        self.attractiveness = len(self.info) * ATTRACTIVENESS_FACTOR
        if len(set(self.info)) > 3:
            self.attractiveness += 0.2

    def absorb_info(self, other_cell):
        """
        Absorb information from another cell (like symbiosis).
        """
        new_info = [item for item in other_cell.info if item not in self.info]
        self.info.extend(new_info)
        self.update_attractiveness()
        self.memory.store(("absorb_info", other_cell.type, len(new_info)))

    def can_fuse(self, other_cell):
        """Check if this cell can fuse with another cell."""
        energy_diff = abs(self.energy - other_cell.energy)
        info_similarity = len(set(self.info) & set(other_cell.info)) / max(len(self.info), len(other_cell.info), 1)
        return (energy_diff < 0.3 and
                info_similarity > 0.5 and
                random.random() < FUSION_PROBABILITY)

    def fuse(self, other_cell):
        """
        Fuse with another cell to create a new, combined cell.
        """
        new_cell = Cell()
        new_cell.x = (self.x + other_cell.x) / 2 if self.x is not None and other_cell.x is not None else None
        new_cell.y = (self.y + other_cell.y) / 2 if self.y is not None and other_cell.y is not None else None
        new_cell.energy = (self.energy + other_cell.energy) / 2
        new_cell.info = list(set(self.info + other_cell.info))
        new_cell.update_attractiveness()
        new_cell.type = self.type if self.type == RADICAL_CELL_TYPE or other_cell.type == RADICAL_CELL_TYPE else NORMAL_CELL_TYPE
        new_cell.cluster_id = self.cluster_id or other_cell.cluster_id
        new_cell.memory.entries = self.memory.entries[-5:] + other_cell.memory.entries[-5:]
        return new_cell

    def step(self, metabolism=None):
        """
        Update the cell for one step.
        """
        self.age += 1
        self.emotions.update(self, {})
        if self.type == RADICAL_CELL_TYPE:
            self.energy -= RADICAL_DECAY
            if self.energy <= 0 or self.age >= RADICAL_LIFESPAN:
                self.type = NORMAL_CELL_TYPE
                self.age = 0
        if metabolism:
            metabolism.consume_energy(self, ENERGY_CONSUMPTION_RATE)
        self._process_messages()

    def _process_messages(self):
        """Process received messages."""
        for msg in self.messages[:]:
            if isinstance(msg.content, list):
                temp_cell = Cell()
                temp_cell.info = msg.content
                self.absorb_info(temp_cell)
            self.messages.remove(msg)

    def receive_message(self, message):
        """Receive a message from another cell."""
        self.messages.append(message)
        self.memory.store(("receive_message", message.type, message.sender))

    def send_message(self, content, message_type="info", ttl=10):
        """
        Create a message to send to other cells.
        """
        from communication import Message
        return Message(self, content, message_type, ttl)

    def can_become_radical(self):
        """Check if this cell can become a radical."""
        return (self.state == ACTIVE and
                self.energy >= RADICAL_ACTIVATION_THRESHOLD and
                self.type != RADICAL_CELL_TYPE and
                len(self.info) > 0)

    def become_radical(self):
        """Transform this cell into a radical."""
        if self.can_become_radical():
            self.type = RADICAL_CELL_TYPE
            if "radical" not in self.info:
                self.info.append("radical")
            self.update_attractiveness()
            self.memory.store(("become_radical", None, self.energy))
            return True
        return False
