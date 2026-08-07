""" constants.py
HALF 3.0: Constants
Centralized parameters for the Holistic Artificial Life Framework.
"""

# ========== COLORVERSE CONSTANTS ==========
DEFAULT_GRID_SIZE = 20
INACTIVE = 0
ACTIVE = 1
INITIAL_ACTIVATION_PROBABILITY = 0.15
MIN_ENERGY = 0.0
MAX_ENERGY = 1.0
NEIGHBORHOOD_SIZE = 8
CYCLE_LENGTH = 100
RADICAL_SPAWN_RATE = 0.01

# ========== CELL TYPES ==========
NORMAL_CELL_TYPE = "normal"
RADICAL_CELL_TYPE = "radical"
CLUSTER_CELL_TYPE = "cluster"

# ========== CELL PROPERTIES ==========
ATTRACTIVENESS_FACTOR = 0.1
RADICAL_ENERGY_BOOST = 0.3
RADICAL_DECAY = 0.1
RADICAL_LIFESPAN = 15
RADICAL_ACTIVATION_THRESHOLD = 0.8
MIN_CLUSTER_SIZE = 3
CLUSTER_STABILITY_THRESHOLD = 0.7
FUSION_PROBABILITY = 0.2

# ========== URASIL CONSTANTS ==========
DEFAULT_AF = 0.5
DEFAULT_PF = 0.5
DEFAULT_RF = 0.5
AF_ADJUSTMENT_INCREMENT = 0.1
HIGH_ENERGY_THRESHOLD = 0.7
LOW_ENERGY_THRESHOLD = 0.3
STABILITY_THRESHOLD = 0.7
INSTABILITY_THRESHOLD = 0.3
EXCITED_AF_THRESHOLD = 0.7
EXCITED_RF_THRESHOLD = 0.7
CHAOTIC_AF_THRESHOLD = 0.3
CHAOTIC_PF_THRESHOLD = 0.3
STABLE_AF_THRESHOLD = 0.6
STABLE_PF_THRESHOLD = 0.6
CURIOUS_AF_THRESHOLD = 0.5
DEFAULT_MOOD = "neutral"
MOODS = [
    "neutral", "curious", "excited", "chaotic",
    "stable", "content", "balanced", "peaceful",
    "adventurous", "thoughtful", "philosophical"
]

# ========== HARMONY CONSTANTS ==========
PRIME_DIRECTIVE = "Fun as the tone of existence"
ETHICS = [
    "fun", "existence", "good-light-laughter",
    "togetherness", "cooperation", "exploration"
]
MIN_PULSE_ENERGY = 0.5
MAX_PULSE_ENERGY = 1.0
MEMORY_SIZE = 100
SHORT_TERM_MEMORY_SIZE = 20
HARMONY_MEMORY_SIZE = 50

# ========== EML CONSTANTS ==========
DEACTIVATION_PROBABILITY = 0.3
REACTIVATION_PROBABILITY = 0.5
EXPLORATION_PROBABILITY = 0.1
FUSION_PROBABILITY = 0.2

# ========== DECISIONS ==========
DECISIONS = [
    "explore",
    "maintain_structure",
    "reduce_energy",
    "observe",
    "fuse",
    "catalyze",
    "share_info",
    "seek_energy"
]

# ========== COMMUNICATION CONSTANTS ==========
MESSAGE_COST = 0.05
MESSAGE_DECAY = 0.95
MESSAGE_TTL = 10

# ========== HIERARCHY CONSTANTS ==========
MIN_META_CLUSTER_SIZE = 3
META_CLUSTER_STABILITY_THRESHOLD = 0.6
MAX_HIERARCHY_LEVELS = 3

# ========== ENERGY CONSTANTS ==========
ENERGY_SOURCE_CAPACITY = 1.0
ENERGY_CONSUMPTION_RATE = 0.05
ENERGY_ABSORPTION_RATE = 0.8
ENERGY_SOURCE_SPAWN_RATE = 0.01

# ========== EMOTION CONSTANTS ==========
EMOTION_THRESHOLDS = {
    'high_energy': 0.8,
    'low_energy': 0.2,
    'high_info': 3,
    'high_stability': 0.7,
    'high_radicals': 5
}
EMOTION_DECAY = 0.95

# ========== SIMULATION CONSTANTS ==========
DEFAULT_SIMULATION_STEPS = 1000
LOG_INTERVAL = 10
VISUALIZATION_INTERVAL = 50
STATS_INTERVAL = 100

# ========== ETHICS CONSTANTS ==========
ETHICS_ENABLED = True
ETHICS_STRICT_MODE = True
ETHICS_LOG_FILE = "half_ethics.log"
ETHICS_REPORT_INTERVAL = 100
