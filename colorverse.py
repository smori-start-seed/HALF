""" 09 colorverse.py
HALF 3.0: Colorverse Module
The emergent world simulation with:
- Cells as information carriers
- Clusters as molecules
- Radicals as caaatalysts
- Energy sources
- Hierarchical organization
- Communication network
"""

from constants import (
    DEFAULT_GRID_SIZE, INITIAL_ACTIVATION_PROBABILITY, INACTIVE, ACTIVE,
    NORMAL_CELL_TYPE, RADICAL_CELL_TYPE, RADICAL_SPAWN_RATE, CYCLE_LENGTH,
    MIN_CLUSTER_SIZE, MIN_META_CLUSTER_SIZE, RADICAL_ACTIVATION_THRESHOLD,
    RADICAL_ENERGY_BOOST
)
from cell import Cell
from cluster import Cluster
from hierarchy import HierarchyManager
from energy import Metabolism, EnergySource
from communication import CommunicationNetwork
from memory import Memory
import random
import json

class Colorverse:
    """
    The emergent world of HALF 3.0, where cells interact, form clusters,
    communicate, and exhibit complex behaviors.
    """

    def __init__(self, size=DEFAULT_GRID_SIZE):
        self.size = size
        self.grid = [[Cell(x=i, y=j) for j in range(size)] for i in range(size)]
        self.clusters = {}
        self.next_cluster_id = 1
        self.energy = 0.0
        self.step_count = 0
        self.metabolism = Metabolism()
        self.communication = CommunicationNetwork()
        self.hierarchy = HierarchyManager()
        self.meta_clusters = {}
        self.metabolism.spawn_sources(size, count=5)
        self._initialize()
        self._detect_clusters()
        self._build_hierarchy()

    def _initialize(self):
        """Initialize the Colorverse with random active cells and radicals."""
        for i in range(self.size):
            for j in range(self.size):
                if random.random() < INITIAL_ACTIVATION_PROBABILITY:
                    self.grid[i][j].state = ACTIVE
                    self.grid[i][j].energy = random.uniform(0.5, 1.0)
                if random.random() < RADICAL_SPAWN_RATE:
                    self.grid[i][j].type = RADICAL_CELL_TYPE
                    self.grid[i][j].info = ["radical"]
                    self.grid[i][j].update_attractiveness()

    def _get_neighbors(self, i, j):
        """Get the 8 neighbors of a cell (Moore neighborhood)."""
        neighbors = []
        for di in [-1, 0, 1]:
            for dj in [-1, 0, 1]:
                if di == 0 and dj == 0:
                    continue
                ni, nj = (i + di) % self.size, (j + dj) % self.size
                neighbors.append(self.grid[ni][nj])
        return neighbors

    def _detect_clusters(self):
        """Detect clusters in the Colorverse."""
        for i in range(self.size):
            for j in range(self.size):
                self.grid[i][j].cluster_id = None
        self.clusters = {}
        self.next_cluster_id = 1
        visited = set()
        for i in range(self.size):
            for j in range(self.size):
                if (i, j) not in visited and self.grid[i][j].state == ACTIVE:
                    cluster = self._grow_cluster(i, j, visited)
                    if len(cluster.cells) >= MIN_CLUSTER_SIZE:
                        cluster.memory = Memory(memory_type="cluster", max_size=100) #
                        self.clusters[self.next_cluster_id] = cluster
                        self.next_cluster_id += 1

    def _grow_cluster(self, i, j, visited):
        """Grow a cluster starting from cell (i, j)."""
        cluster = Cluster(self.next_cluster_id)
        stack = [(i, j)]
        while stack:
            ci, cj = stack.pop()
            if (ci, cj) in visited:
                continue
            visited.add((ci, cj))
            cell = self.grid[ci][cj]
            if cell.state == ACTIVE:
                cluster.add_cell(cell)
                for ni, nj in [(ci+di, cj+dj) for di in [-1, 0, 1] for dj in [-1, 0, 1] if not (di == 0 and dj == 0)]:
                    ni, nj = ni % self.size, nj % self.size
                    if (ni, nj) not in visited:
                        neighbor = self.grid[ni][nj]
                        if neighbor.state == ACTIVE:
                            common_info = set(cell.info) & set(neighbor.info)
                            if len(common_info) > 0 or len(cell.info) == 0 or len(neighbor.info) == 0:
                                stack.append((ni, nj))
        return cluster

    def _build_hierarchy(self):
        """Build the hierarchical organization of clusters."""
        self.meta_clusters = self.hierarchy.build_hierarchy(self.clusters)
        # Falls MetaCluster auch Memory braucht:
        for meta in self.meta_clusters.values():
            meta.memory = Memory(memory_type="meta_cluster", max_size=200) 
        
    def step(self):
        """Evolve the Colorverse by one step."""
        self.step_count += 1
        self.communication.process_messages()
        new_grid = [[Cell(x=i, y=j) for j in range(self.size)] for i in range(self.size)]
        for i in range(self.size):
            for j in range(self.size):
                cell = self.grid[i][j]
                neighbors = self._get_neighbors(i, j)
                self.metabolism.extract_energy(cell, 0.1)
                new_cell = self._update_cell(cell, neighbors)
                new_grid[i][j] = new_cell
        self.grid = new_grid
        self._detect_clusters()
        self._build_hierarchy()
        if self.step_count % CYCLE_LENGTH == 0:
            self._spawn_radicals()
        self._random_communication()
        self.energy = self._calculate_energy()

    def _spawn_radicals(self):
        """Spawn new radical cells periodically."""
        for i in range(self.size):
            for j in range(self.size):
                if (random.random() < RADICAL_SPAWN_RATE and
                    self.grid[i][j].state == ACTIVE and
                    self.grid[i][j].type != RADICAL_CELL_TYPE):
                    self.grid[i][j].become_radical()

    def _random_communication(self):
        """Random communication events between cells/clusters."""
        for _ in range(3):
            i1, j1 = random.randint(0, self.size-1), random.randint(0, self.size-1)
            i2, j2 = random.randint(0, self.size-1), random.randint(0, self.size-1)
            cell1 = self.grid[i1][j1]
            cell2 = self.grid[i2][j2]
            if cell1.state == ACTIVE and cell2.state == ACTIVE and cell1.info:
                msg = cell1.send_message(random.choice(cell1.info), "info", 5)
                self.communication.send_message(cell1, cell2, msg.content, msg.type)
        if len(self.clusters) > 1:
            cluster_ids = list(self.clusters.keys())
            if len(cluster_ids) >= 2:
                cid1, cid2 = random.sample(cluster_ids, 2)
                cluster1 = self.clusters[cid1]
                cluster2 = self.clusters[cid2]
                if cluster1.shared_info:
                    msg_content = random.choice(list(cluster1.shared_info))
                    self.communication.send_message(cid1, cid2, msg_content, "cluster_info")

    def _update_cell(self, cell, neighbors):
        """Update a single cell based on its neighbors."""
        new_cell = Cell(x=cell.x, y=cell.y)
        new_cell.state = cell.state
        new_cell.energy = cell.energy
        new_cell.info = cell.info.copy()
        new_cell.type = cell.type
        new_cell.age = cell.age + 1
        new_cell.cluster_id = cell.cluster_id
        active_neighbors = sum(1 for n in neighbors if n.state == ACTIVE)
        if cell.state == ACTIVE and active_neighbors < 2 and cell.energy < 0.3:
            new_cell.state = INACTIVE
            new_cell.energy = 0.0
            new_cell.info = []
            new_cell.type = NORMAL_CELL_TYPE
            return new_cell
        if cell.state == INACTIVE and active_neighbors >= 3:
            new_cell.state = ACTIVE
            new_cell.energy = min(1.0, cell.energy + 0.2)
        for neighbor in neighbors:
            if neighbor.state == ACTIVE and neighbor.attractiveness > cell.attractiveness:
                new_cell.absorb_info(neighbor)
        if cell.type == RADICAL_CELL_TYPE:
            for neighbor in neighbors:
                if random.random() < 0.5:
                    neighbor.absorb_info(cell)
                    neighbor.energy = min(1.0, neighbor.energy + RADICAL_ENERGY_BOOST)
        if (cell.state == ACTIVE and
            cell.energy >= RADICAL_ACTIVATION_THRESHOLD and
            cell.type != RADICAL_CELL_TYPE and
            random.random() < 0.1):
            new_cell.type = RADICAL_CELL_TYPE
            new_cell.info.append("radical")
            new_cell.update_attractiveness()
        for neighbor in neighbors:
            if cell.can_fuse(neighbor):
                new_cell = cell.fuse(neighbor)
                break
        return new_cell

    def _calculate_energy(self):
        """Calculate the average energy of the Colorverse."""
        total_energy = 0.0
        active_cells = 0
        for i in range(self.size):
            for j in range(self.size):
                if self.grid[i][j].state == ACTIVE:
                    total_energy += self.grid[i][j].energy
                    active_cells += 1
        return total_energy / (self.size ** 2) if active_cells > 0 else 0.0

    def get_state(self):
        """Return the current state as a dictionary."""
        pattern = []
        for i in range(self.size):
            pattern_row = []
            for j in range(self.size):
                cell = self.grid[i][j]
                pattern_row.append({
                    'state': cell.state,
                    'energy': cell.energy,
                    'type': cell.type,
                    'info': cell.info.copy(),
                    'cluster_id': cell.cluster_id,
                    'attractiveness': cell.attractiveness,
                    'emotion': cell.emotions.get_dominant_emotion() if hasattr(cell, 'emotions') else None,
                    'messages': len(cell.messages)
                })
            pattern.append(pattern_row)
        clusters_data = {
            cid: {
                'size': len(cluster.cells),
                'stability': cluster.stability,
                'info': list(cluster.shared_info),
                'center': (cluster.center_x, cluster.center_y),
                'messages': len(cluster.messages)
            }
            for cid, cluster in self.clusters.items()
        }
        hierarchy_data = {
            level: [self.meta_clusters[mid].__repr__() for mid in mids]
            for level, mids in self.hierarchy.get_hierarchy_levels().items()
        }
        return {
            'energy': self.energy,
            'pattern': pattern,
            'clusters': clusters_data,
            'hierarchy': hierarchy_data,
            'step': self.step_count,
            'communication_stats': self.communication.get_stats(),
            'energy_stats': self.metabolism.get_stats()
        }

    def print_grid(self):
        """Print the Colorverse as ASCII art with enhanced visualization."""
        print("\n" + "=" * (self.size * 2 + 2))
        print(f"HALF 3.0 - Step {self.step_count} | Energy: {self.energy:.2f}")
        print("=" * (self.size * 2 + 2))
        for i in range(self.size):
            row = []
            for j in range(self.size):
                cell = self.grid[i][j]
                if cell.state == INACTIVE:
                    row.append(' . ')
                elif cell.type == RADICAL_CELL_TYPE:
                    row.append(' R ')
                elif cell.cluster_id is not None:
                    cid = cell.cluster_id % 10
                    row.append(f' {cid} ')
                else:
                    emotion = cell.emotions.get_dominant_emotion() if hasattr(cell, 'emotions') else None
                    emotion_char = {
                        'joy': '☺',
                        'fear': '☠',
                        'curiosity': '?',
                        'excitement': '!',
                        'contentment': '✓',
                        'optimism': '+',
                        'pessimism': '-',
                        'alertness': '⚠'
                    }.get(emotion, '*')
                    row.append(f' {emotion_char} ')
            print(''.join(row))
        if self.clusters:
            print("\nClusters:")
            for cid, cluster in self.clusters.items():
                print(f"  {cid}: {len(cluster.cells)} cells, stability={cluster.stability:.2f}, info={list(cluster.shared_info)}")
        if self.meta_clusters:
            print("\nMeta-Clusters:")
            for mid, meta in self.meta_clusters.items():
                print(f"  {mid}: {len(meta.clusters)} clusters, stability={meta.meta_stability:.2f}")
        print("=" * (self.size * 2 + 2) + "\n")

    def save_state(self, filename="half_state.json"):
        """Save the current state of the Colorverse to a file."""
        state = {
            'size': self.size,
            'step_count': self.step_count,
            'energy': self.energy,
            'grid': [
                [
                    {
                        'x': cell.x,
                        'y': cell.y,
                        'state': cell.state,
                        'energy': cell.energy,
                        'type': cell.type,
                        'info': cell.info,
                        'cluster_id': cell.cluster_id,
                        'attractiveness': cell.attractiveness
                    }
                    for cell in row
                ]
                for row in self.grid
            ],
            'clusters': {
                cid: {
                    'cells': [(cell.x, cell.y) for cell in cluster.cells],
                    'shared_info': list(cluster.shared_info),
                    'stability': cluster.stability
                }
                for cid, cluster in self.clusters.items()
            },
            'energy_sources': [
                {'x': src.x, 'y': src.y, 'remaining': src.remaining}
                for src in self.metabolism.energy_sources
            ],
            'communication': self.communication.message_history,
            'metabolism': self.metabolism.get_stats()
        }
        with open(filename, 'w') as f:
            json.dump(state, f, indent=2)
        print(f"State saved to {filename}")

    def load_state(self, filename="half_state.json"):
        """Load a Colorverse state from a file."""
        with open(filename, 'r') as f:
            state = json.load(f)
        self.size = state['size']
        self.grid = [[None for _ in range(self.size)] for _ in range(self.size)]
        self.step_count = state['step_count']
        self.energy = state['energy']
        for i, row in enumerate(state['grid']):
            for j, cell_data in enumerate(row):
                cell = Cell(x=cell_data['x'], y=cell_data['y'])
                cell.state = cell_data['state']
                cell.energy = cell_data['energy']
                cell.type = cell_data['type']
                cell.info = cell_data['info']
                cell.cluster_id = cell_data.get('cluster_id')
                cell.attractiveness = cell_data.get('attractiveness', 0.0)
                self.grid[i][j] = cell
        self.metabolism.energy_sources = []
        for src_data in state.get('energy_sources', []):
            self.metabolism.energy_sources.append(EnergySource(src_data['x'], src_data['y'], src_data['remaining']))
        self._detect_clusters()
        self._build_hierarchy()
        print(f"State loaded from {filename}")
