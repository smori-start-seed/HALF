"""
HALF 3.0: Emotions Module
Implements an emotion system for cells based on their state and environment.
"""

from constants import EMOTION_THRESHOLDS, EMOTION_DECAY
import random

class Emotion:
    """
    Represents an emotion with intensity and duration.
    """

    def __init__(self, emotion_type, intensity=1.0):
        self.type = emotion_type
        self.intensity = intensity
        self.duration = random.randint(5, 15)  # Steps this emotion lasts

    def decay(self):
        """Decay the emotion over time."""
        self.intensity *= EMOTION_DECAY
        self.duration -= 1
        return self.duration <= 0  # True if emotion should be removed

    def __repr__(self):
        return f"Emotion({self.type}, intensity={self.intensity:.2f}, duration={self.duration})"

class EmotionSystem:
    """
    Manages emotions for cells based on their state and environment.
    """

    def __init__(self):
        self.emotions = {}  # {emotion_type: Emotion}
        self.emotion_history = []

    def update(self, cell, world_state):
        """
        Update emotions based on cell state and world.
        """
        # Remove decayed emotions
        self.emotions = {k: v for k, v in self.emotions.items() if not v.decay()}

        # Determine current emotions based on cell state
        new_emotions = self._determine_emotions(cell, world_state)

        # Add new emotions
        for emotion_type, intensity in new_emotions.items():
            if emotion_type in self.emotions:
                # Strengthen existing emotion
                self.emotions[emotion_type].intensity = min(1.0, self.emotions[emotion_type].intensity + intensity * 0.5)
                self.emotions[emotion_type].duration = random.randint(5, 15)
            else:
                # Add new emotion
                self.emotions[emotion_type] = Emotion(emotion_type, intensity)

        # Record emotion state
        self.emotion_history.append({
            'emotions': {k: v.intensity for k, v in self.emotions.items()},
            'step': len(self.emotion_history)
        })

    def _determine_emotions(self, cell, world_state):
        """
        Determine which emotions the cell should feel based on its state.
        """
        emotions = {}

        # Base emotions on cell properties
        if cell.energy > EMOTION_THRESHOLDS['high_energy']:
            emotions['joy'] = 0.8
        elif cell.energy < EMOTION_THRESHOLDS['low_energy']:
            emotions['fear'] = 0.9

        if len(cell.info) > EMOTION_THRESHOLDS['high_info']:
            emotions['curiosity'] = 0.7

        if cell.type == 'radical':
            emotions['excitement'] = 0.8

        if cell.cluster_id is not None and world_state.get('clusters'):
            cluster = world_state['clusters'].get(cell.cluster_id)
            if cluster and cluster.get('stability', 0) > EMOTION_THRESHOLDS['high_stability']:
                emotions['contentment'] = 0.6

        # Emotions based on world state
        if world_state.get('energy', 0) > EMOTION_THRESHOLDS['high_energy']:
            emotions['optimism'] = 0.5
        elif world_state.get('energy', 0) < EMOTION_THRESHOLDS['low_energy']:
            emotions['pessimism'] = 0.6

        if world_state.get('radical_count', 0) > EMOTION_THRESHOLDS['high_radicals']:
            emotions['alertness'] = 0.7

        return emotions

    def get_dominant_emotion(self):
        """
        Get the current dominant emotion.
        """
        if not self.emotions:
            return None
        return max(self.emotions.items(), key=lambda x: x[1].intensity)[0]

    def get_emotion_intensity(self, emotion_type):
        """
        Get the intensity of a specific emotion.
        """
        emotion = self.emotions.get(emotion_type)
        return emotion.intensity if emotion else 0.0

    def clear(self):
        """Clear all emotions."""
        self.emotions = {}

    def __repr__(self):
        return f"EmotionSystem({', '.join(f'{k}:{v.intensity:.1f}' for k, v in self.emotions.items())})"
