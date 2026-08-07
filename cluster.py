""" 03 cluster.py
HALF 3.0: Cluster Module
Clusters are groups of cells that share information and behave as a unit.
Now with communication capabilities and support for hierarchy.
"""

from constants import MIN_CLUSTER_SIZE, CLUSTER_STABILITY_THRESHOLD
from cell import Cell

class Cluster:
    """
    A cluster of cells that share information and act as a unit.
    """

    def __init__(self, cluster_id):
        self.cluster_id = cluster_id
        self.cells = []
        self.shared_info = set()
        self.stability = 0.0
        self.center_x = 0
        self.center_y = 0
        self.messages = []
        self.memory = None
        
    def __len__(self):
        """Return the number of cells in this cluster."""
        return len(self.cells)
        
    def add_cell(self, cell):
        """Add a cell to the cluster."""
        if cell not in self.cells:
            self.cells.append(cell)
            cell.cluster_id = self.cluster_id
            self.shared_info.update(cell.info)
            self._update_center()
            self.stability = self.calculate_stability()

    def _update_center(self):
        """Update the center of mass of the cluster."""
        if not self.cells:
            return
        total_x = sum(cell.x for cell in self.cells if cell.x is not None)
        total_y = sum(cell.y for cell in self.cells if cell.y is not None)
        count = len([cell for cell in self.cells if cell.x is not None and cell.y is not None])
        if count > 0:
            self.center_x = total_x / count
            self.center_y = total_y / count

    def calculate_stability(self):
        """Calculate stability based on shared info and cell count.
        Returns a value between 0.0 and 1.0.
        """
        if not self.cells:
            return 0.0
        info_density = min(1.0, len(self.shared_info) / len(self.cells))
        size_factor = min(1.0, len(self.cells) / MIN_CLUSTER_SIZE)
        return (info_density + size_factor) / 2


    def is_stable(self):
        """Check if the cluster is stable."""
        return self.stability >= CLUSTER_STABILITY_THRESHOLD

    def remove_cell(self, cell):
        """Remove a cell from the cluster."""
        if cell in self.cells:
            self.cells.remove(cell)
            cell.cluster_id = None
            self.shared_info = set()
            for c in self.cells:
                self.shared_info.update(c.info)
            self._update_center()
            self.stability = self.calculate_stability()
            return True
        return False

    def get_cell_at(self, x, y):
        """Get the cell at position (x, y) in the cluster, if any."""
        for cell in self.cells:
            if cell.x == x and cell.y == y:
                return cell
        return None

    def send_message(self, content, message_type="info", ttl=10):
        """
        Send a message from this cluster.
        """
        from communication import Message
        return Message(self.cluster_id, content, message_type, ttl)

    def receive_message(self, message):
        """Receive a message for this cluster."""
        self.messages.append(message)
        for cell in self.cells:
            cell.receive_message(message)
        if self.memory:
            self.memory.store(("receive_message", message.type, message.sender))

    def process_messages(self):
        """Process all messages for this cluster."""
        for msg in self.messages[:]:
            self.messages.remove(msg)

    def get_info_density(self):
        """Get the information density of the cluster."""
        if not self.cells:
            return 0.0
        return len(self.shared_info) / len(self.cells)
