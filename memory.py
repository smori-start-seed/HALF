""" memory.py
HALF 3.0: Memory Module
Implements short-term and long-term memory for cells and clusters.
"""

from constants import MEMORY_SIZE, SHORT_TERM_MEMORY_SIZE
import json
from datetime import datetime

class Memory:
    """
    A memory system that allows cells and clusters to remember past events.
    Supports both short-term (volatile) and long-term (persistent) memory.
    """

    def __init__(self, memory_type="short_term", max_size=SHORT_TERM_MEMORY_SIZE):
        self.type = memory_type
        self.max_size = max_size
        self.entries = []
        self.associations = {}

    def store(self, event, outcome=None):
        """
        Store an event in memory.
        """
        timestamp = datetime.now().isoformat()
        entry = {
            'timestamp': timestamp,
            'event': event,
            'outcome': outcome
        }
        self.entries.append(entry)
        if len(self.entries) > self.max_size:
            self.entries.pop(0)
        if outcome is not None:
            event_str = str(event)
            if event_str not in self.associations:
                self.associations[event_str] = []
            self.associations[event_str].append(outcome)
        return entry

    def recall(self, event, max_entries=5):
        """
        Recall similar past events from memory.
        """
        event_str = str(event)
        exact_matches = [e for e in self.entries if str(e['event']) == event_str]
        partial_matches = []
        if isinstance(event, (list, dict)):
            for e in self.entries:
                if self._similar(event, e['event']):
                    partial_matches.append(e)
        all_matches = exact_matches + partial_matches
        return sorted(all_matches, key=lambda x: x['timestamp'], reverse=True)[:max_entries]

    def _similar(self, a, b, threshold=0.7):
        """Check if two events are similar (for partial matching)."""
        if a == b:
            return True
        if isinstance(a, dict) and isinstance(b, dict):
            common_keys = set(a.keys()) & set(b.keys())
            if not common_keys:
                return False
            similarity = sum(1 for k in common_keys if a[k] == b[k]) / len(common_keys)
            return similarity > threshold
        return False

    def get_associations(self, event):
        """Get outcomes associated with a given event pattern."""
        event_str = str(event)
        return self.associations.get(event_str, [])

    def save_to_file(self, filename):
        """Save memory to a JSON file."""
        with open(filename, 'w') as f:
            json.dump({
                'type': self.type,
                'entries': self.entries,
                'associations': self.associations
            }, f, indent=2)

    def load_from_file(self, filename):
        """Load memory from a JSON file."""
        with open(filename, 'r') as f:
            data = json.load(f)
            self.type = data['type']
            self.entries = data['entries']
            self.associations = data['associations']

    def clear(self):
        """Clear all memory entries."""
        self.entries = []
        self.associations = {}

    def __len__(self):
        return len(self.entries)
