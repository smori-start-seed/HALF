
""" alf_main.py
HALF 3.0: Main Execution Module
The heart of HALF, orchestrating the Single and Double Loops with:
- Full ethics enforcement
- Visualization
- CLI arguments
- Statistics

"""

from colorverse import Colorverse
from urasil import Urasil
from harmony import Harmony
from eml import EML
from ethics import EthicsEnforcer, GOLDEN_CODE
from constants import (
    DEFAULT_SIMULATION_STEPS, LOG_INTERVAL,
    VISUALIZATION_INTERVAL, STATS_INTERVAL, ETHICS_ENABLED,
    ETHICS_STRICT_MODE, ETHICS_REPORT_INTERVAL
)
import time
import argparse
import json
from datetime import datetime

def main():
    parser = argparse.ArgumentParser(
        description="Run HALF 3.0 simulation with ethical constraints",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=GOLDEN_CODE
    )
    parser.add_argument("--size", type=int, default=20,
                       help="Size of the Colorverse grid (default: 20)")
    parser.add_argument("--steps", type=int, default=DEFAULT_SIMULATION_STEPS,
                       help="Number of steps to simulate (default: 1000)")
    parser.add_argument("--visualize", action="store_true",
                       help="Enable ASCII visualization")
    parser.add_argument("--stats", action="store_true",
                       help="Show detailed statistics")
    parser.add_argument("--no-ethics", action="store_true",
                       help="Disable ethics checking (NOT RECOMMENDED)")
    parser.add_argument("--save", type=str, metavar="FILE",
                       help="Save final state to JSON file")
    parser.add_argument("--load", type=str, metavar="FILE",
                       help="Load initial state from JSON file")
    parser.add_argument("--ethics-report", type=str, metavar="FILE",
                       help="Save ethics report to JSON file")

    args = parser.parse_args()

    if not args.load and not args.no_ethics:
        print("=" * 80)
        print("HALF 3.0: Holistic Artificial Life Framework")
        print("Bound by the Golden Code of Ethics:")
        print("=" * 80)
        print(GOLDEN_CODE)
        print("=" * 80)
        print("\nTo disable ethics checking (NOT RECOMMENDED), use --no-ethics")
        print("=" * 80 + "\n")

    if args.load:
        colorverse = Colorverse(size=args.size)
        try:
            colorverse.load_state(args.load)
            print(f"Loaded state from {args.load}")
        except Exception as e:
            print(f"Error loading state: {e}")
            colorverse = Colorverse(size=args.size)
    else:
        colorverse = Colorverse(size=args.size)

    urasil = Urasil()
    harmony = Harmony()
    eml = EML()

    ethics_enforcer = EthicsEnforcer(strict_mode=ETHICS_STRICT_MODE and not args.no_ethics)
    ethics_violations = 0

    print(f"Simulation parameters:")
    print(f"- Grid size: {colorverse.size}x{colorverse.size}")
    print(f"- Steps: {args.steps}")
    print(f"- Ethics checking: {'ENABLED (strict mode)' if ETHICS_ENABLED and not args.no_ethics else 'DISABLED (NOT RECOMMENDED)'}")
    print(f"- Visualization: {'enabled' if args.visualize else 'disabled'}")
    print(f"- Statistics: {'enabled' if args.stats else 'disabled'}")
    print("\nStarting simulation... (Press Ctrl+C to stop)\n")

    try:
        for step in range(args.steps):
            if ETHICS_ENABLED and not args.no_ethics:
                ethics_status = ethics_enforcer.get_ethics_status()
                if not ethics_status['is_ethical']:
                    print(f"\nETHICS VIOLATION DETECTED at step {step}:")
                    for violation in ethics_status['violations']:
                        print(f"  - {violation}")
                    print("Simulation aborted due to ethical constraints.")
                    if args.ethics_report:
                        with open(args.ethics_report, 'w') as f:
                            json.dump(ethics_status, f, indent=2)
                    return

            world_state = eml.read_world(colorverse)
            meaning = urasil.interpret(world_state)
            harmony_check = harmony.resonate(meaning['meaning'], context=urasil)
            energy_level = harmony.pulse(urasil)
            new_options = harmony.spark([meaning['meaning']], urasil)
            decision = urasil.decide(meaning, harmony_check)

            if ETHICS_ENABLED and not args.no_ethics:
                allowed, message, modified_decision = ethics_enforcer.enforce(
                    decision, context=world_state, urasil=urasil,
                    harmony=harmony, colorverse=colorverse
                )
                if not allowed:
                    ethics_violations += 1
                    print(f"Step {step}: ETHICS BLOCKED '{decision}': {message}")
                    if ETHICS_STRICT_MODE:
                        decision = "observe"
                    else:
                        print(f"  -> Proceeding with caution...")
                elif modified_decision:
                    decision = modified_decision

            harmony.log_decision(decision, "executed")
            eml.apply(decision, colorverse)
            colorverse.step()

            new_world_state = eml.read_world(colorverse)
            outcome = "good" if new_world_state['energy'] > 0.5 else "neutral"
            if new_world_state['energy'] < 0.3:
                outcome = "bad"

            urasil.remember_decision(decision, outcome)
            harmony.remember_reflection(decision, outcome, urasil)

            if ETHICS_ENABLED and not args.no_ethics and step % ETHICS_REPORT_INTERVAL == 0:
                ethics_status = ethics_enforcer.get_ethics_status()
                if ethics_status['violations'] or ethics_status['warnings']:
                    print(f"\nETHICS REPORT at step {step}:")
                    if ethics_status['violations']:
                        print("  VIOLATIONS:")
                        for v in ethics_status['violations']:
                            print(f"    - {v}")
                    if ethics_status['warnings']:
                        print("  WARNINGS:")
                        for w in ethics_status['warnings']:
                            print(f"    - {w}")

            if step % LOG_INTERVAL == 0:
                ethics_status = ethics_enforcer.get_ethics_status()
                ethics_indicator = "⚠️" if ethics_status['warnings'] else "✅"
                print(f"Step {step:4d}: Energy={colorverse.energy:.2f}, "
                      f"Mood={urasil.mood:12s}, Decision={decision:20s}, "
                      f"Clusters={len(colorverse.clusters):2d}, "
                      f"Radicals={world_state.get('radical_count', 0):2d}, "
                      f"Harmony={harmony_check:.2f}, "
                      f"Ethics={ethics_indicator}")

            if args.visualize and step % VISUALIZATION_INTERVAL == 0:
                colorverse.print_grid()

            if args.stats and step % STATS_INTERVAL == 0:
                print("\n" + "=" * 60)
                print("DETAILED STATISTICS")
                print("=" * 60)
                print(f"Urasil: {urasil}")
                print(f"Harmony: {harmony.get_stats()}")
                print(f"Communication: {colorverse.communication.get_stats()}")
                print(f"Energy: {colorverse.metabolism.get_stats()}")
                print(f"Clusters: {len(colorverse.clusters)}")
                print(f"Meta-Clusters: {len(colorverse.meta_clusters)}")
                print(f"Ethics: {ethics_enforcer.get_ethics_status()}")
                print("=" * 60 + "\n")

    except KeyboardInterrupt:
        print("\nSimulation stopped by user.")
        final_stats = {
            'step': step,
            'energy': colorverse.energy,
            'mood': urasil.mood,
            'clusters': len(colorverse.clusters),
            'meta_clusters': len(colorverse.meta_clusters),
            'decisions_made': len(harmony.decision_history),
            'urasil_memory': len(urasil.memory.entries),
            'harmony_memory': len(harmony.memory.entries),
            'ethics_violations': ethics_violations
        }
        print("\nFinal Statistics:")
        for k, v in final_stats.items():
            print(f"- {k.replace('_', ' ').title()}: {v}")

        if args.save:
            try:
                colorverse.save_state(args.save)
                print(f"\nState saved to {args.save}")
            except Exception as e:
                print(f"\nError saving state: {e}")

        if args.ethics_report:
            try:
                with open(args.ethics_report, 'w') as f:
                    json.dump(ethics_enforcer.get_ethics_status(), f, indent=2)
                print(f"Ethics report saved to {args.ethics_report}")
            except Exception as e:
                print(f"\nError saving ethics report: {e}")

if __name__ == "__main__":
    main()
