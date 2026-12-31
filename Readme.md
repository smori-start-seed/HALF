# HALF 3.0: Holistic Artificial Life Framework

> *Double-Loop Cognition mit ethischem Framework. Zellen tragen Information
> wie lebende Organismen — und jede Aktion braucht das Wort des Gates.*

---

## Features

- **Double-Loop Architecture**: Reactive (Single Loop) + Reflective (Double Loop) cognition
- **Information-Based Cells**: Cells carry and share information like living organisms
- **Cluster as Molecules**: Stable structures of knowledge
- **Radicals as Catalysts**: Dynamic agents that accelerate information flow
- **Hierarchical Organization**: Clusters of clusters for complex patterns
- **Energy Metabolism**: Cells consume and produce energy
- **Emotion System**: Cells have emotional states that influence decisions
- **Communication Network**: Cells and clusters exchange information
- **Memory System**: Cells and clusters remember past events
- **🔒 Ethics Framework + Gate**: Comprehensive ethical constraints with consent integration

## Das Gate

HALFs `EthicsEnforcer` ist mit dem Consent-Gate (`Gate.py`) integriert:

- Jede Aktion erfordert vorherige Consent via Gate (Kanal: `half-<action>`)
- Consent wird in `vereinbarungen.json` (Ledger) gespeichert
- Alle Versuche werden in `gate_log.json` protokolliert
- Im Strict-Mode werden Aktionen ohne Consent blockiert
- Im Non-Strict-Mode fragt das Gate interaktiv nach

## Ethischer Hinweis

HALF enthält ein striktes Ethics-Framework. Lies [ETHICS.md](ETHICS.md)
vor der Nutzung.

**HALF ist nur für Forschungs- und Bildungszwecke.**
Kommerzielle, militärische oder schädliche Verwendungen sind strikt untersagt.

## Die Technik darunter

- **Gate-integriert**: Consent-Prüfung vor jeder Aktion durch `EthicsEnforcer`
- **Python 3.8+**, stdlib only
- **Start**: `python3 alf_main.py`

---

*HALF ist für Forschungs- und Bildungszwecke. Kommerzielle, militärische
oder schädliche Verwendungen sind strikt untersagt.*
