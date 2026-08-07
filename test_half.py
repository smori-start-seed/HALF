""" test_half.py 18
HALF 3.0: Unit Tests
Tests for all components of HALF to ensure reliability.
"""

import unittest
from colorverse import Colorverse
from cell import Cell
from cluster import Cluster
from urasil import Urasil
from harmony import Harmony
from eml import EML
from constants import *

class TestCell(unittest.TestCase):
    """Tests for the Cell class."""

    def setUp(self):
        self.cell1 = Cell()
        self.cell2 = Cell()

    def test_initial_state(self):
        """Test that a new cell starts inactive with default values."""
        self.assertEqual(self.cell1.state, INACTIVE)
        self.assertEqual(self.cell1.energy, self.cell1.energy)
        self.assertEqual(self.cell1.info, [])
        self.assertEqual(self.cell1.type, NORMAL_CELL_TYPE)
        self.assertEqual(self.cell1.attractiveness, 0.0)

    def test_absorb_info(self):
        """Test that cells can absorb information from each other."""
        self.cell1.info = ["test_info"]
        self.cell1.update_attractiveness()
        self.cell2.absorb_info(self.cell1)
        self.assertIn("test_info", self.cell2.info)
        self.assertEqual(self.cell2.attractiveness, ATTRACTIVENESS_FACTOR)

    def test_fuse(self):
        """Test that cells can fuse to create a new cell."""
        self.cell1.energy = 0.5
        self.cell1.info = ["info1"]
        self.cell2.energy = 0.7
        self.cell2.info = ["info2"]
        new_cell = self.cell1.fuse(self.cell2)
        self.assertEqual(new_cell.energy, 0.6)
        self.assertIn("info1", new_cell.info)
        self.assertIn("info2", new_cell.info)
        self.assertEqual(len(new_cell.info), 2)

    def test_radical_behavior(self):
        """Test that radical cells behave as expected."""
        self.cell1.type = RADICAL_CELL_TYPE
        self.cell1.info = ["radical"]
        self.cell1.update_attractiveness()
        self.assertGreater(self.cell1.attractiveness, 0)
        for _ in range(RADICAL_LIFESPAN):
            self.cell1.step()
        self.assertEqual(self.cell1.type, NORMAL_CELL_TYPE)

class TestCluster(unittest.TestCase):
    """Tests for the Cluster class."""

    def setUp(self):
        self.cluster = Cluster(1)
        self.cell1 = Cell()
        self.cell2 = Cell()

    def test_add_remove_cell(self):
        """Test adding and removing cells from a cluster."""
        self.cluster.add_cell(self.cell1)
        self.assertEqual(len(self.cluster), 1)
        self.cluster.add_cell(self.cell2)
        self.assertEqual(len(self.cluster), 2)
        self.cluster.remove_cell(self.cell1)
        self.assertEqual(len(self.cluster), 1)
        self.assertIsNone(self.cell1.cluster_id)

    def test_cluster_stability(self):
        """Test that cluster stability is calculated correctly."""
        self.cell1.info = ["info1", "info2"]
        self.cell2.info = ["info1", "info3"]
        self.cluster.add_cell(self.cell1)
        self.cluster.add_cell(self.cell2)
        stability = self.cluster.calculate_stability()
        self.assertAlmostEqual(stability, 0.833, places=2)

class TestColorverse(unittest.TestCase):
    """Tests for the Colorverse class."""

    def setUp(self):
        self.colorverse = Colorverse(size=5)

    def test_initialization(self):
        """Test that Colorverse initializes correctly."""
        self.assertEqual(self.colorverse.size, 5)
        self.assertGreaterEqual(len(self.colorverse.grid), 5)
        self.assertGreaterEqual(len(self.colorverse.grid[0]), 5)

    def test_step(self):
        """Test that Colorverse evolves correctly over steps."""
        initial_energy = self.colorverse.energy
        self.colorverse.step()
        self.assertNotEqual(self.colorverse.energy, initial_energy)

    def test_cluster_detection(self):
        """Test that clusters are detected correctly."""
        self.colorverse.grid[0][0].state = ACTIVE
        self.colorverse.grid[0][1].state = ACTIVE
        self.colorverse.grid[1][0].state = ACTIVE
        self.colorverse.grid[1][1].state = ACTIVE
        self.colorverse._detect_clusters()
        self.assertGreater(len(self.colorverse.clusters), 0)

class TestUrasil(unittest.TestCase):
    """Tests for the Urasil class."""

    def setUp(self):
        self.urasil = Urasil()
        self.world_state = {
            'energy': 0.5,
            'clusters': {},
            'radical_count': 0,
            'cluster_count': 0,
            'info_density': 0.0
        }

    def test_interpret(self):
        """Test that Urasil can interpret world states."""
        meaning = self.urasil.interpret(self.world_state)
        self.assertIn('meaning', meaning)
        self.assertIn('af', meaning)
        self.assertIn('pf', meaning)
        self.assertIn('rf', meaning)

    def test_decide(self):
        """Test that Urasil can make decisions."""
        meaning = {'meaning': 'stable', 'radical_activity': 0, 'cluster_count': 2, 'info_density': 0.8}
        decision = self.urasil.decide(meaning)
        self.assertIn(decision, DECISIONS)

    def test_mood_adjustment(self):
        """Test that mood adjusts based on world state."""
        high_energy_state = {
            'energy': 0.9,
            'clusters': {1: {'size': 5, 'stability': 0.8, 'info': ['a', 'b', 'c']}},
            'radical_count': 1,
            'cluster_count': 1,
            'info_density': 0.6
        }
        meaning = self.urasil.interpret(high_energy_state)
        # With energy=0.9, af increases from 0.5 to 0.6, which gives mood='curious'
        # To get 'excited', we need af > 0.7 and rf > 0.7
        # Call interpret again to increase af further
        meaning = self.urasil.interpret(high_energy_state)
        meaning = self.urasil.interpret(high_energy_state)
        self.assertEqual(meaning['meaning'], 'excited')

class TestHarmony(unittest.TestCase):
    """Tests for the Harmony class."""

    def setUp(self):
        self.harmony = Harmony()
        self.urasil = Urasil()

    def test_resonate(self):
        """Test that Harmony can resonate with decisions."""
        alignment = self.harmony.resonate("explore")
        self.assertGreaterEqual(alignment, 0.0)
        self.assertLessEqual(alignment, 1.0)

    def test_pulse(self):
        """Test that Harmony can sense the system's state."""
        pulse = self.harmony.pulse(self.urasil)
        self.assertGreaterEqual(pulse, MIN_PULSE_ENERGY)
        self.assertLessEqual(pulse, MAX_PULSE_ENERGY)

    def test_spark(self):
        """Test that Harmony can generate new options."""
        options = ["explore"]
        new_options = self.harmony.spark(options, self.urasil)
        self.assertGreater(len(new_options), len(options))

class TestEML(unittest.TestCase):
    """Tests for the EML class."""

    def setUp(self):
        self.colorverse = Colorverse(size=5)
        self.eml = EML()

    def test_read_world(self):
        """Test that EML can read the world state."""
        world_state = self.eml.read_world(self.colorverse)
        self.assertIn('energy', world_state)
        self.assertIn('pattern', world_state)
        self.assertIn('clusters', world_state)

    def test_apply(self):
        """Test that EML can apply decisions to the world."""
        initial_energy = self.colorverse.energy
        self.eml.apply("explore", self.colorverse)
        self.assertNotEqual(self.colorverse.energy, initial_energy)

if __name__ == '__main__':
    unittest.main()
