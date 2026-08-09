""" 10 urasil.py
HALF 3.0: Urasil Module
The cognitive core of HALF, implementing:
- Double-loop cognition (reactive + reflective)
- Memory-based decision making
- Emotion-aware reasoning
- Hierarchy consideration
Urasil.py
"""

from constants import (
    DEFAULT_AF, DEFAULT_PF, DEFAULT_RF, DEFAULT_MOOD, MOODS,
    HIGH_ENERGY_THRESHOLD, LOW_ENERGY_THRESHOLD, STABILITY_THRESHOLD,
    INSTABILITY_THRESHOLD, EXCITED_AF_THRESHOLD, EXCITED_RF_THRESHOLD,
    CHAOTIC_AF_THRESHOLD, CHAOTIC_PF_THRESHOLD, STABLE_AF_THRESHOLD,
    STABLE_PF_THRESHOLD, CURIOUS_AF_THRESHOLD, AF_ADJUSTMENT_INCREMENT,
    DECISIONS
)
from memory import Memory
import random

class Urasil:
    """
    The cognitive core of HALF 3.0. Implements double-loop cognition by:
    1. Making decisions based on current state (Single Loop)
    2. Adjusting its decision-making rules (Double Loop)
    3. Using memory to learn from past experiences
    """

    def __init__(self):
        self.af = DEFAULT_AF
        self.pf = DEFAULT_PF
        self.rf = DEFAULT_RF
        self.mood = DEFAULT_MOOD
        self.memory = Memory(memory_type="long_term", max_size=100)
        self.last_decision = None
        self.last_outcome = None

    def _adjust_af(self, energy, clusters, radicals):
        """
        Adjust activation factor based on energy, clusters, and radicals.
        """
        unstable_clusters = sum(1 for c in clusters.values() if not c.get('is_stable', False))
        radical_activity = radicals
        if energy > HIGH_ENERGY_THRESHOLD or unstable_clusters > 2 or radical_activity > 3:
            return min(1.0, self.af + AF_ADJUSTMENT_INCREMENT)
        elif energy < LOW_ENERGY_THRESHOLD:
            return max(0.0, self.af - AF_ADJUSTMENT_INCREMENT)
        return self.af

    def _adjust_pf(self, clusters):
        """
        Adjust persistence factor based on cluster stability.
        """
        stable_clusters = sum(1 for c in clusters.values() if c.get('is_stable', False))
        unstable_clusters = sum(1 for c in clusters.values() if not c.get('is_stable', False))
        if stable_clusters > unstable_clusters:
            return min(1.0, self.pf + AF_ADJUSTMENT_INCREMENT)
        else:
            return max(0.0, self.pf - AF_ADJUSTMENT_INCREMENT)

    def _adjust_rf(self, energy, clusters):
        """
        Adjust resonance factor based on energy and cluster info density.
        """
        total_info = sum(len(c.get('info', [])) for c in clusters.values())
        total_cells = sum(c.get('size', 0) for c in clusters.values())
        info_density = total_info / total_cells if total_cells > 0 else 0
        return min(1.0, (energy + info_density) / 2)

    def _calculate_mood(self, energy, clusters, radicals, hierarchy):
        """
        Determine mood based on current state and history.
        """
        radical_clusters = sum(1 for c in clusters.values()
                              if any('radical' in info for info in c.get('info', [])))
        info_rich_clusters = sum(1 for c in clusters.values() if len(c.get('info', [])) > 2)
        meta_clusters = len(hierarchy.get('level_2', []))
        if self.af > EXCITED_AF_THRESHOLD and self.rf > EXCITED_RF_THRESHOLD:
            return "excited"
        elif self.af < CHAOTIC_AF_THRESHOLD and self.pf < CHAOTIC_PF_THRESHOLD:
            return "chaotic"
        elif self.af > STABLE_AF_THRESHOLD and self.pf > STABLE_PF_THRESHOLD:
            return "stable"
        elif self.af > CURIOUS_AF_THRESHOLD:
            return "curious"
        elif radical_clusters > 0:
            return "adventurous"
        elif info_rich_clusters > 0:
            return "thoughtful"
        elif meta_clusters > 0:
            return "philosophical"
        else:
            return "neutral"

    def interpret(self, world_state):
        """
        Convert world state into meaning with all available context.
        """
        energy = world_state['energy']
        clusters = world_state['clusters']
        radicals = world_state.get('radical_count', 0)
        hierarchy = world_state.get('hierarchy', {})
        for cid, cluster in clusters.items():
            cluster['is_stable'] = cluster.get('stability', 0) >= 0.7
        self.af = self._adjust_af(energy, clusters, radicals)
        self.pf = self._adjust_pf(clusters)
        self.rf = self._adjust_rf(energy, clusters)
        self.mood = self._calculate_mood(energy, clusters, radicals, hierarchy)
        self.memory.store({
            'type': 'interpretation',
            'energy': energy,
            'clusters': len(clusters),
            'radicals': radicals,
            'mood': self.mood,
            'af': self.af,
            'pf': self.pf,
            'rf': self.rf,
            'step': world_state.get('step', 0)
        })
        return {
            'meaning': self.mood,
            'af': self.af,
            'pf': self.pf,
            'rf': self.rf,
            'radical_activity': radicals,
            'cluster_count': len(clusters),
            'info_density': sum(len(c.get('info', [])) for c in clusters.values()) / len(clusters) if clusters else 0,
            'meta_cluster_count': len(hierarchy.get('level_2', []))
        }

    def decide(self, meaning, harmony_check=None):
        """
        Make a decision based on meaning, harmony feedback, and memory.
        """
        mood = meaning['meaning']
        radical_activity = meaning['radical_activity']
        cluster_count = meaning['cluster_count']
        info_density = meaning['info_density']
        meta_cluster_count = meaning.get('meta_cluster_count', 0)
        similar_situations = self.memory.recall({
            'mood': mood,
            'radical_activity': radical_activity,
            'cluster_count': cluster_count
        }, max_entries=5)
        if similar_situations:
            outcomes = [s['outcome'] for s in similar_situations if 'outcome' in s and s['outcome'] is not None]
            if outcomes:
                # Map string outcomes to numeric values for proper comparison
                outcome_scores = {'bad': 0, 'neutral': 1, 'good': 2}
                best_outcome = max(outcomes, key=lambda x: outcome_scores.get(x, 0))
                for s in similar_situations:
                    if s.get('outcome') == best_outcome and 'decision' in s:
                        candidate_decision = s['decision']
                        if candidate_decision in DECISIONS:
                            return candidate_decision
        if harmony_check is not None and harmony_check < 0.5:
            ethical_decisions = ["explore", "observe", "maintain_structure"]
            if mood == "stable":
                return "share_info"
            elif mood == "chaotic":
                return "reduce_energy"
            else:
                return random.choice(ethical_decisions)
        if mood == "stable" and info_density > 0.7:
            return "maintain_structure"
        elif mood == "chaotic" or radical_activity > 3:
            return "reduce_energy"
        elif mood == "excited" and cluster_count < 5:
            return "explore"
        elif mood == "curious" and radical_activity > 0:
            return "catalyze"
        elif mood == "adventurous" and cluster_count > 2:
            return "fuse"
        elif mood == "thoughtful" and info_density > 0.5:
            return "share_info"
        elif mood == "philosophical" and meta_cluster_count > 0:
            return "observe"
        elif mood == "stable" and meta_cluster_count > 0:
            return "seek_energy"
        else:
            return random.choice(DECISIONS)

    def remember_decision(self, decision, outcome):
        """
        Store the decision and its outcome in memory.
        """
        self.memory.store({
            'type': 'decision',
            'decision': decision,
            'outcome': outcome,
            'mood': self.mood,
            'af': self.af,
            'pf': self.pf,
            'rf': self.rf,
            'step': len(self.memory.entries)
        })
        self.last_decision = decision
        self.last_outcome = outcome
        if outcome == "bad":
            if decision == "explore":
                self.af = max(0.0, self.af - 0.1)
            elif decision == "fuse":
                self.pf = max(0.0, self.pf - 0.1)

    def get_memory_stats(self):
        """Get statistics about the memory."""
        return {
            'total_entries': len(self.memory.entries),
            'recent_decisions': [e['decision'] for e in self.memory.entries[-5:] if e.get('type') == 'decision']
        }

    def __repr__(self):
        return (f"Urasil(mood={self.mood}, af={self.af:.2f}, pf={self.pf:.2f}, rf={self.rf:.2f}, "
                f"memory_entries={len(self.memory.entries)})")
