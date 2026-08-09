""" 17 utils.py
HALF 3.0: Utility Functions
Helper functions for visualization, analysis, and debugging. utils.py 
"""

from constants import DEFAULT_GRID_SIZE, ACTIVE, RADICAL_CELL_TYPE
import json
import time

def save_simulation_state(colorverse, urasil, harmony, step, filename="simulation_state.json"):
    """
    Save the current state of the simulation to a JSON file.
    """
    state = {
        'step': step,
        'colorverse': {
            'size': colorverse.size,
            'energy': colorverse.energy,
            'grid': [
                [
                    {
                        'state': cell.state,
                        'energy': cell.energy,
                        'type': cell.type,
                        'info': cell.info.copy(),
                        'cluster_id': cell.cluster_id,
                        'attractiveness': cell.attractiveness
                    }
                    for cell in row
                ]
                for row in colorverse.grid
            ],
            'clusters': {
                cid: {
                    'size': len(cluster.cells),
                    'stability': cluster.stability,
                    'info': list(cluster.shared_info)
                }
                for cid, cluster in colorverse.clusters.items()
            }
        },
        'urasil': {
            'mood': urasil.mood,
            'af': urasil.af,
            'pf': urasil.pf,
            'rf': urasil.rf,
            'memory': [e for e in urasil.memory.entries]
        },
        'harmony': {
            'memory': [e for e in harmony.memory.entries],
            'decision_history': harmony.decision_history
        }
    }
    with open(filename, 'w') as f:
        json.dump(state, f, indent=2)
    print(f"Simulation state saved to {filename}")

def load_simulation_state(filename="simulation_state.json"):
    """
    Load a simulation state from a JSON file.
    """
    with open(filename, 'r') as f:
        state = json.load(f)
    return state

def print_simulation_stats(colorverse, urasil, harmony):
    """Print detailed statistics about the current simulation state."""
    print("\n" + "=" * 60)
    print("HALF 3.0: Simulation Statistics")
    print("=" * 60)
    print("\n[Colorverse]")
    print(f"- Size: {colorverse.size}x{colorverse.size}")
    print(f"- Energy: {colorverse.energy:.4f}")
    print(f"- Active cells: {sum(1 for i in range(colorverse.size) for j in range(colorverse.size) if colorverse.grid[i][j].state == ACTIVE)}")
    print(f"- Radical cells: {sum(1 for i in range(colorverse.size) for j in range(colorverse.size) if colorverse.grid[i][j].type == RADICAL_CELL_TYPE)}")
    print(f"- Clusters: {len(colorverse.clusters)}")
    for cid, cluster in colorverse.clusters.items():
        print(f"  - Cluster {cid}: {len(cluster.cells)} cells, stability={cluster.stability:.2f}, info={list(cluster.shared_info)}")
    print("\n[Urasil]")
    print(f"- Mood: {urasil.mood}")
    print(f"- AF: {urasil.af:.4f}, PF: {urasil.pf:.4f}, RF: {urasil.rf:.4f}")
    print(f"- Memory entries: {len(urasil.memory.entries)}")
    print("\n[Harmony]")
    print(f"- Memory entries: {len(harmony.memory.entries)}")
    print(f"- Decision history: {len(harmony.decision_history)}")
    print("=" * 60 + "\n")

def run_simulation_with_stats(steps=1000, visualize_interval=50):
    """
    Run a simulation with periodic statistics and visualization.
    """
    from colorverse import Colorverse
    from urasil import Urasil
    from harmony import Harmony
    from eml import EML
    colorverse = Colorverse()
    urasil = Urasil()
    harmony = Harmony()
    eml = EML()
    for step in range(steps):
        world_state = eml.read_world(colorverse)
        meaning = urasil.interpret(world_state)
        harmony_check = harmony.resonate(meaning['mood'], context=urasil)
        energy_level = harmony.pulse(urasil)
        new_options = harmony.spark([meaning['mood']], urasil)
        decision = urasil.decide(meaning, harmony_check)
        harmony.log_decision(decision, "executed")
        eml.apply(decision, colorverse)
        colorverse.step()
        mood = meaning.get('meaning', 'neutral')
        outcome = "good" if colorverse.energy > 0.5 else "neutral"
        urasil.remember_decision(decision, outcome)
        harmony.remember_reflection(decision, outcome, urasil)
        if step % visualize_interval == 0:
            print_simulation_stats(colorverse, urasil, harmony)
            colorverse.print_grid()
            time.sleep(1)
    return colorverse, urasil, harmony
