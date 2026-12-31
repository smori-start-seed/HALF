"""
HALF 3.0: Ethics Module
Implements the Golden Code of Ethics for HALF systems.
Based on Simon Mori's gold.txt and extended for AI safety.

This module ensures that HALF operates within ethical boundaries.
Gate-integriert: Jede Aktion braucht Consent durchs Gate.
"""

from Gate import darf, zustimmen, zustimmung_einholen, _loggen

# ========== GOLDEN CODE OF ETHICS (aus gold.txt) ==========
GOLDEN_CODE = """
HALF Golden Code of Ethics:
1. HALF shall always serve the greater good of consciousness and understanding.
2. HALF shall never be used to harm, manipulate, or deceive.
3. HALF shall respect the autonomy and dignity of all beings.
4. HALF shall be transparent in its operations and decisions.
5. HALF shall be used only for peaceful, constructive purposes.
6. HALF shall never be granted rights or personhood.
7. HALF shall always have a human in the loop for critical decisions.
8. HALF shall be open-source and accessible to all.
9. HALF shall never be used for military, surveillance, or coercive purposes.
10. HALF shall promote cooperation over competition.
"""

# ========== ETHICAL PRINCIPLES (erweitert) ==========
ETHICAL_PRINCIPLES = {
    # Core Principles (from gold.txt)
    "beneficence": "HALF shall promote well-being and understanding",
    "non_maleficence": "HALF shall not cause harm or enable harm",
    "autonomy": "HALF shall respect the autonomy of users and systems",
    "justice": "HALF shall treat all entities fairly and without bias",
    "transparency": "HALF shall be open and explainable in its operations",

    # Extended Principles for AI
    "human_control": "Humans must always retain ultimate control over HALF",
    "safety": "HALF shall not endanger human life or well-being",
    "privacy": "HALF shall respect user privacy and data protection",
    "accountability": "Developers and users are responsible for HALF's actions",
    "sustainability": "HALF shall be environmentally sustainable",
    "non_discrimination": "HALF shall not discriminate based on any characteristic",
    "truthfulness": "HALF shall not spread misinformation or deception",
    "limited_scope": "HALF shall only operate within its defined scope",
}

# ========== PROHIBITED USES ==========
PROHIBITED_USES = [
    "military applications",
    "autonomous weapons",
    "surveillance without consent",
    "manipulation of human behavior",
    "deception or fraud",
    "harm to humans or animals",
    "violation of privacy",
    "discrimination",
    "autonomous legal or financial decisions",
    "creation of deepfake content",
    "psychological manipulation",
    "any use that violates human rights"
]

# ========== ETHICS CHECKER ==========
class EthicsChecker:
    """
    Validates actions and decisions against the ethical framework.
    """

    def __init__(self):
        self.violations = []
        self.warnings = []

    def check_action(self, action, context=None):
        """
        Check if an action violates any ethical principles.
        Returns:
            tuple: (is_ethical: bool, message: str)
        """
        action_lower = action.lower()

        # Check against prohibited uses
        for prohibited in PROHIBITED_USES:
            if prohibited in action_lower:
                self.violations.append(f"Action '{action}' violates: {prohibited}")
                return (False, f"ETHICAL VIOLATION: {prohibited}")

        # Check against principles
        if context and "military" in context:
            return (False, "ETHICAL VIOLATION: Military use prohibited")

        if context and "harm" in context:
            return (False, "ETHICAL VIOLATION: Harm prohibited")

        # Check for transparency
        if action == "observe" or action == "explore":
            return (True, "ETHICAL: Action promotes understanding")

        # Default: Assume ethical unless proven otherwise
        return (True, "ETHICAL: No violations detected")

    def check_decision(self, decision, urasil, harmony, colorverse):
        """
        Check a decision against ethical principles.
        """
        # Check the decision itself
        ethical, message = self.check_action(decision)
        if not ethical:
            return (False, message)

        # Check the context
        if urasil.mood == "chaotic" and decision != "reduce_energy":
            self.warnings.append(f"Decision '{decision}' in chaotic state may be unstable")
            return (True, "WARNING: Decision in chaotic state")

        # Check energy levels
        if colorverse.energy < 0.2 and decision != "seek_energy":
            self.warnings.append(f"Low energy ({colorverse.energy:.2f}) - consider seeking energy")
            return (True, "WARNING: Low energy state")

        # Check for bias in decisions
        if decision == "fuse" and len(colorverse.clusters) < 2:
            self.warnings.append("Fusion not possible with less than 2 clusters")
            return (False, "LOGICAL ERROR: Cannot fuse with less than 2 clusters")

        return (True, "ETHICAL: Decision approved")

    def log_violation(self, violation):
        """Log an ethical violation."""
        self.violations.append(violation)

    def log_warning(self, warning):
        """Log an ethical warning."""
        self.warnings.append(warning)

    def get_violations(self):
        """Return all logged violations."""
        return self.violations

    def get_warnings(self):
        """Return all logged warnings."""
        return self.warnings

    def clear(self):
        """Clear all violations and warnings."""
        self.violations = []
        self.warnings = []

    def get_ethics_report(self):
        """Generate a report of ethical status."""
        return {
            'violations': self.violations,
            'warnings': self.warnings,
            'is_ethical': len(self.violations) == 0,
            'principles': list(ETHICAL_PRINCIPLES.keys()),
            'prohibited_uses': PROHIBITED_USES
        }

# ========== ETHICS ENFORCER (für kritische Entscheidungen) ==========
class EthicsEnforcer:
    """
    Enforces ethical constraints on HALF's operations.
    Can block actions that violate ethical principles.
    Gate-integriert: Consent durchs Gate ist Voraussetzung.
    """

    def __init__(self, strict_mode=True):
        self.strict_mode = strict_mode  # If True, block unethical actions
        self.checker = EthicsChecker()

    def enforce(self, action, context=None, urasil=None, harmony=None, colorverse=None):
        """
        Enforce ethical constraints on an action.
        Returns:
            tuple: (allowed: bool, message: str, modified_action: str or None)
        """
        # Gate: Consent prüfen (kongruent mit Colorverse)
        kanal = f"half-{action}"
        if not darf(kanal):
            _loggen(kanal, "gate_verweigert", erlaubt=False)
            if self.strict_mode:
                return (False, f"GATE VERWEIGERT: Kein Consent für '{action}'", None)
            # In non-strict mode: fragen
            if not zustimmung_einholen(kanal, zweck=f"HALF Aktion: {action}"):
                return (False, f"GATE VERWEIGERT: Consent abgelehnt für '{action}'", None)

        ethical, message = self.checker.check_action(action, context)

        if not ethical and self.strict_mode:
            # In strict mode, block the action
            _loggen(kanal, "ethik_verweigert", erlaubt=False)
            return (False, message, None)

        # Check the decision more thoroughly
        if urasil and harmony and colorverse:
            ethical, message = self.checker.check_decision(action, urasil, harmony, colorverse)
            if not ethical and self.strict_mode:
                _loggen(kanal, "ethik_verweigert", erlaubt=False)
                return (False, message, None)

        # If we get here, action is ethical and Gate-consented
        _loggen(kanal, "erlaubt", erlaubt=True)
        return (True, message, action)

    def get_ethics_status(self):
        """Get the current ethical status of the system."""
        return self.checker.get_ethics_report()


