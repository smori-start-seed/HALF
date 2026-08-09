"""
HALF 3.0: EML (Experience-Motor-Link) Module
The sensory-motor interface between Colorverse and Urasil/Harmony.
Now with:
- Cluster-aware actions
- Energy management
- Communication support
- Hierarchy consideration
"""

from cell import Cell
from constants import (
    DEACTIVATION_PROBABILITY, REACTIVATION_PROBABILITY,
    EXPLORATION_PROBABILITY, FUSION_PROBABILITY
)
import random

class EML:
    """
    The sensory-motor interface of HALF 3.0.
    Translates between the Colorverse and the cognitive components.
    """

    @staticmethod
    def read_world(colorverse):
        """Read the current state of the world, including all new features."""
        world_state = colorverse.get_state()

        # Add additional derived metrics
        world_state['radical_count'] = sum(
            1 for row in world_state['pattern']
            for cell in row
            if cell['type'] == 'radical'
        )

        # Count cells by type
        type_counts = {}
        for row in world_state['pattern']:
            for cell in row:
                cell_type = cell['type']
                type_counts[cell_type] = type_counts.get(cell_type, 0) + 1
        world_state['type_counts'] = type_counts

        # Calculate average attractiveness
        total_attractiveness = sum(
            cell['attractiveness'] for row in world_state['pattern'] for cell in row
        )
        active_cells = sum(
            1 for row in world_state['pattern'] for cell in row if cell['state'] == 1
        )
        world_state['avg_attractiveness'] = total_attractiveness / active_cells if active_cells > 0 else 0.0

        return world_state

    @staticmethod
    def apply(decision, colorverse):
        """
        Apply a decision to the Colorverse.
        Now supports all new decision types and considers the hierarchy.
        """
        if decision == "reduce_energy":
            # Deactivate random active cells
            for i in range(colorverse.size):
                for j in range(colorverse.size):
                    if (colorverse.grid[i][j].state == 1 and
                        random.random() < DEACTIVATION_PROBABILITY):
                        colorverse.grid[i][j].state = 0
                        colorverse.grid[i][j].energy = 0.0
                        colorverse.grid[i][j].info = []

        elif decision == "maintain_structure":
            # Reactivate neighbors of stable cells
            for cluster in colorverse.clusters.values():
                if cluster.is_stable():
                    for cell in cluster.cells:
                        for di in [-1, 0, 1]:
                            for dj in [-1, 0, 1]:
                                if di == 0 and dj == 0:
                                    continue
                                ni, nj = (cell.x + di) % colorverse.size, (cell.y + dj) % colorverse.size
                                neighbor = colorverse.grid[ni][nj]
                                if random.random() < REACTIVATION_PROBABILITY:
                                    neighbor.state = 1
                                    neighbor.energy = min(1.0, neighbor.energy + 0.2)

        elif decision == "explore":
            # Activate random cells to explore new patterns
            for i in range(colorverse.size):
                for j in range(colorverse.size):
                    if random.random() < EXPLORATION_PROBABILITY:
                        colorverse.grid[i][j].state = 1
                        colorverse.grid[i][j].energy = random.uniform(0.5, 1.0)

        elif decision == "fuse":
            # Encourage cell fusion
            for i in range(colorverse.size):
                for j in range(colorverse.size):
                    cell = colorverse.grid[i][j]
                    if cell.state == 1:
                        neighbors = colorverse._get_neighbors(i, j)
                        for neighbor in neighbors:
                            if cell.can_fuse(neighbor) and random.random() < FUSION_PROBABILITY * 2:
                                new_cell = cell.fuse(neighbor)
                                colorverse.grid[i][j] = new_cell
                                # Find and replace the neighbor
                                for ni in range(colorverse.size):
                                    for nj in range(colorverse.size):
                                        if colorverse.grid[ni][nj] is neighbor:
                                            colorverse.grid[ni][nj] = Cell(x=ni, y=nj)
                                            break
                                    else:
                                        continue
                                    break

        elif decision == "catalyze":
            # Spawn new radicals or boost existing ones
            for i in range(colorverse.size):
                for j in range(colorverse.size):
                    if random.random() < 0.05:  # 5% chance to catalyze
                        cell = colorverse.grid[i][j]
                        if cell.state == 1:
                            cell.become_radical()

        elif decision == "share_info":
            # Encourage information sharing between clusters
            if len(colorverse.clusters) > 1:
                cluster_ids = list(colorverse.clusters.keys())
                c1_id, c2_id = random.sample(cluster_ids, 2)
                c1 = colorverse.clusters[c1_id]
                c2 = colorverse.clusters[c2_id]

                if c1.shared_info and c2.shared_info:
                    # Share a random piece of info
                    info_to_share = random.choice(list(c1.shared_info))
                    if info_to_share not in c2.shared_info:
                        # Send a message
                        colorverse.communication.send_message(
                            c1.cluster_id,
                            c2.cluster_id,
                            info_to_share,
                            "info_sharing"
                        )

        elif decision == "seek_energy":
            # Move cells toward energy sources
            for source in colorverse.metabolism.energy_sources:
                # Find cells near the source
                for di in [-1, 0, 1]:
                    for dj in [-1, 0, 1]:
                        ni, nj = (source.x + di) % colorverse.size, (source.y + dj) % colorverse.size
                        cell = colorverse.grid[ni][nj]
                        if cell.state == 1 and cell.energy < 0.8:
                            # Move cell closer to energy (in this simple model, just activate nearby cells)
                            cell.energy = min(1.0, cell.energy + 0.1)

        elif decision == "observe":
            # Do nothing - just observe (but log the observation)
            pass

        # After any decision, process messages
        colorverse.communication.process_messages()
        # Recalculate energy after applying the decision
        colorverse.energy = colorverse._calculate_energy()
