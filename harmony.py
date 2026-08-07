""" 11 harmony.py
HALF 3.0: Harmony Framework
The metacognitive layer of HALF, implementing:
- Double-loop reflection
- Ethics enforcement
- Memory of past reflections
- Adaptive rule adjustment
harmony.py
"""

from constants import (
    PRIME_DIRECTIVE, ETHICS, MIN_PULSE_ENERGY, MAX_PULSE_ENERGY,
    MEMORY_SIZE, HARMONY_MEMORY_SIZE, DECISIONS
)
from memory import Memory
import random

class Harmony:
    """
    The metacognitive layer of HALF 3.0. Implements the Double Loop by:
    1. Observing Urasil's decisions (Single Loop output)
    2. Reflecting on those decisions (Double Loop)
    3. Adjusting Urasil's decision-making rules
    4. Enforcing ethical constraints
    """

    def __init__(self):
        self.prime_directive = PRIME_DIRECTIVE
        self.ethics = ETHICS
        self.memory = Memory(memory_type="harmony", max_size=HARMONY_MEMORY_SIZE)
        self.decision_history = []
        self.rule_adjustments = {
            decision: {'af': 0.0, 'pf': 0.0, 'rf': 0.0}
            for decision in DECISIONS
        }

    def resonate(self, intent, context=None):
        """
        Align intent with prime directive and ethics.
        """
        from ethics import ETHICAL_PRINCIPLES, PROHIBITED_USES
        intent_lower = str(intent).lower()
        alignment = sum(1 for ethic in self.ethics if ethic in intent_lower)
        base_score = alignment / len(self.ethics)
        for prohibited in PROHIBITED_USES:
            if prohibited in intent_lower:
                return 0.0
        for principle, description in ETHICAL_PRINCIPLES.items():
            if principle in intent_lower:
                base_score = min(1.0, base_score + 0.1)
        if context and hasattr(context, 'memory'):
            similar_decisions = [m for m in context.memory.entries
                               if m.get('decision') == intent and m.get('outcome') == 'good']
            if similar_decisions:
                base_score = min(1.0, base_score + 0.2)
            recent_failures = [m for m in context.memory.entries[-10:]
                              if m.get('decision') == intent and m.get('outcome') == 'bad']
            if recent_failures:
                base_score = max(0.0, base_score - 0.3)
        if context and hasattr(context, 'emotions'):
            emotion = context.emotions.get_dominant_emotion()
            if emotion in ['joy', 'excitement']:
                base_score = min(1.0, base_score * 1.1)
            elif emotion in ['fear', 'pessimism']:
                base_score = max(0.0, base_score * 0.9)
        if context and hasattr(context, 'meta_cluster_count'):
            if context.meta_cluster_count > 0:
                base_score = min(1.0, base_score * 1.05)
        return base_score

    def pulse(self, urasil=None):
        """
        Sense the system's current state.
        """
        if urasil:
            base_energy = random.uniform(MIN_PULSE_ENERGY, MAX_PULSE_ENERGY)
            mood_factor = {
                'excited': 1.2,
                'chaotic': 0.8,
                'stable': 1.1,
                'curious': 1.05,
                'adventurous': 1.15,
                'thoughtful': 0.95,
                'philosophical': 1.0,
                'neutral': 1.0
            }.get(urasil.mood, 1.0)
            factor_balance = (urasil.af + urasil.pf + urasil.rf) / 3
            factor_factor = 1.0 + (factor_balance - 0.5) * 0.2
            memory_factor = 1.0 - (len(urasil.memory.entries) / (urasil.memory.max_size * 2))
            memory_factor = max(0.5, min(1.5, memory_factor))
            return min(MAX_PULSE_ENERGY, base_energy * mood_factor * factor_factor * memory_factor)
        return random.uniform(MIN_PULSE_ENERGY, MAX_PULSE_ENERGY)

    def spark(self, options, urasil=None):
        """
        Generate novel options based on current context and history.
        """
        new_options = [f"{opt}_enhanced" for opt in options]
        # Ensure we always have at least one more option than input
        if len(new_options) <= len(options):
            new_options.append("explore")
        if urasil:
            successful_decisions = [m['decision'] for m in urasil.memory.entries
                                   if m.get('type') == 'decision' and m.get('outcome') == 'good']
            if successful_decisions:
                new_options.append(f"repeat_{random.choice(successful_decisions)}")
            recent_moods = [m.get('mood') for m in urasil.memory.entries[-5:]
                          if m.get('type') == 'interpretation']
            if recent_moods and all(mood in ['stable', 'content', 'balanced'] for mood in recent_moods):
                new_options.append("explore_new_territory")
            if urasil.memory.entries:
                last_state = urasil.memory.entries[-1]
                if (last_state.get('cluster_count', 0) > 3 and
                    last_state.get('info_density', 0) < 0.5):
                    new_options.append("fuse_clusters")
            if urasil.memory.entries:
                last_energy = urasil.memory.entries[-1].get('energy', 0.5)
                if last_energy < 0.3:
                    new_options.append("seek_energy_urgently")
        return new_options

    def root(self, decision, urasil=None):
        """
        Ground the decision in reality by checking feasibility.
        """
        if urasil:
            if decision == "fuse" and urasil.mood in ["chaotic", "fear"]:
                return f"{decision}_not_feasible_mood"
            elif decision == "catalyze" and urasil.af < 0.5:
                return f"{decision}_low_activation"
            elif decision == "explore" and urasil.energy < 0.3:
                return f"{decision}_low_energy"
            elif decision == "share_info" and len(urasil.memory.entries) < 5:
                return f"{decision}_insufficient_memory"
        return f"{decision}_rooted"

    def song(self, narrative, urasil=None):
        """
        Maintain narrative coherence by checking if the decision fits the system's history.
        """
        if urasil:
            if narrative == "maintain_structure":
                recent_decisions = [m.get('decision') for m in urasil.memory.entries[-3:]
                                   if m.get('type') == 'decision']
                if recent_decisions and "explore" in recent_decisions:
                    return f"{narrative}_inconsistent_with_history"
            emotion = urasil.emotions.get_dominant_emotion() if hasattr(urasil, 'emotions') else None
            if emotion == "fear" and narrative == "explore":
                return f"{narrative}_emotionally_inconsistent"
        return f"{narrative}_coherent"

    def remember_reflection(self, decision, outcome, urasil_state):
        """Store a reflection in memory for future reference."""
        reflection = {
            'decision': decision,
            'outcome': outcome,
            'urasil_state': {
                'mood': urasil_state.mood,
                'af': urasil_state.af,
                'pf': urasil_state.pf,
                'rf': urasil_state.rf
            },
            'adjustments': self.rule_adjustments.get(decision, {}).copy()
        }
        self.memory.store(reflection)
        if outcome == "bad":
            if decision in self.rule_adjustments:
                self.rule_adjustments[decision]['af'] = max(-0.5, self.rule_adjustments[decision]['af'] - 0.1)
        elif outcome == "good":
            if decision in self.rule_adjustments:
                self.rule_adjustments[decision]['af'] = min(0.5, self.rule_adjustments[decision]['af'] + 0.1)

    def log_decision(self, decision, outcome):
        """Log a decision and its outcome for statistics."""
        self.decision_history.append({
            'decision': decision,
            'outcome': outcome,
            'step': len(self.decision_history)
        })
        if len(self.decision_history) > MEMORY_SIZE * 2:
            self.decision_history.pop(0)

    def get_rule_adjustment(self, decision):
        """Get the current rule adjustment for a decision."""
        return self.rule_adjustments.get(decision, {'af': 0.0, 'pf': 0.0, 'rf': 0.0})

    def get_stats(self):
        """Get Harmony statistics."""
        return {
            'memory_entries': len(self.memory.entries),
            'decision_history': len(self.decision_history),
            'rule_adjustments': self.rule_adjustments
        }

    def __repr__(self):
        return (f"Harmony(prime_directive='{self.prime_directive[:20]}...', "
                f"memory_entries={len(self.memory.entries)})")
