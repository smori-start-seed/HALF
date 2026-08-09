"""
HALF 3.0: Energy Module
Implements energy sources and metabolism for cells.
"""

from constants import (
    ENERGY_SOURCE_CAPACITY, ENERGY_CONSUMPTION_RATE,
    ENERGY_ABSORPTION_RATE, ENERGY_SOURCE_SPAWN_RATE
)
import random

class EnergySource:
    """
    A source of energy in the Colorverse.
    Cells can extract energy from sources to perform actions.
    """

    def __init__(self, x, y, capacity=ENERGY_SOURCE_CAPACITY):
        """
        Initialize an energy source.
        Args:
            x, y: Position in the grid
            capacity: Maximum energy the source can provide
        """
        self.x = x
        self.y = y
        self.capacity = capacity
        self.remaining = capacity
        self.age = 0

    def extract(self, amount):
        """
        Extract energy from the source.
        Args:
            amount: Amount of energy to extract
        Returns:
            Actual amount extracted (may be less than requested)
        """
        actual = min(amount, self.remaining)
        self.remaining -= actual
        return actual

    def replenish(self, amount):
        """
        Replenish the energy source (e.g., from external input).
        """
        self.remaining = min(self.capacity, self.remaining + amount)

    def step(self):
        """
        Update the energy source for one step.
        """
        self.age += 1
        # Naturally replenish a small amount
        self.replenish(0.05)

    def is_depleted(self):
        """
        Check if the energy source is depleted.
        """
        return self.remaining <= 0

    def __repr__(self):
        return f"EnergySource({self.x},{self.y}, remaining={self.remaining:.2f})"

class Metabolism:
    """
    Manages energy consumption and extraction for cells.
    """

    def __init__(self):
        self.energy_sources = []
        self.energy_history = []

    def add_source(self, x, y, capacity=ENERGY_SOURCE_CAPACITY):
        """
        Add a new energy source to the Colorverse.
        """
        source = EnergySource(x, y, capacity)
        self.energy_sources.append(source)
        return source

    def spawn_sources(self, colorverse_size, count=5):
        """
        Spawn random energy sources in the Colorverse.
        """
        for _ in range(count):
            x = random.randint(0, colorverse_size - 1)
            y = random.randint(0, colorverse_size - 1)
            self.add_source(x, y)

    def get_nearby_sources(self, x, y, radius=2):
        """
        Get energy sources within a certain radius.
        """
        return [
            source for source in self.energy_sources
            if abs(source.x - x) <= radius and abs(source.y - y) <= radius
        ]

    def consume_energy(self, cell, amount):
        """
        Consume energy for a cell's actions.
        Args:
            cell: The cell consuming energy
            amount: Amount of energy to consume
        Returns:
            True if successful, False if not enough energy
        """
        if cell.energy < amount:
            return False

        cell.energy -= amount
        self.energy_history.append({
            'cell': (cell.x, cell.y),
            'amount': amount,
            'type': 'consumption',
            'step': len(self.energy_history)
        })
        return True

    def extract_energy(self, cell, amount):
        """
        Extract energy from nearby sources for a cell.
        """
        nearby = self.get_nearby_sources(cell.x, cell.y)
        total_extracted = 0

        for source in nearby:
            if total_extracted >= amount:
                break
            extracted = source.extract(amount - total_extracted)
            total_extracted += extracted
            cell.energy = min(1.0, cell.energy + extracted * ENERGY_ABSORPTION_RATE)

        if total_extracted > 0:
            self.energy_history.append({
                'cell': (cell.x, cell.y),
                'amount': total_extracted,
                'type': 'extraction',
                'step': len(self.energy_history)
            })

        return total_extracted

    def step(self):
        """
        Update all energy sources.
        """
        for source in self.energy_sources:
            source.step()

        # Occasionally spawn new sources
        if random.random() < ENERGY_SOURCE_SPAWN_RATE:
            x = random.randint(0, 20)  # Assuming default size
            y = random.randint(0, 20)
            self.add_source(x, y)

    def get_stats(self):
        """
        Get energy statistics.
        """
        return {
            'total_sources': len(self.energy_sources),
            'total_extracted': sum(e['amount'] for e in self.energy_history if e['type'] == 'extraction'),
            'total_consumed': sum(e['amount'] for e in self.energy_history if e['type'] != 'extraction')
        }
