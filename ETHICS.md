# HALF 3.0: Ethics Framework

## 📜 Golden Code of Ethics

This framework is based on Simon Mori's `gold.txt` and ensures that HALF operates within strict ethical boundaries.

### Core Principles

1. **Beneficence**: HALF shall promote well-being and understanding.
2. **Non-Maleficence**: HALF shall not cause harm or enable harm.
3. **Autonomy**: HALF shall respect the autonomy of users and systems.
4. **Justice**: HALF shall treat all entities fairly and without bias.
5. **Transparency**: HALF shall be open and explainable in its operations.
6. **Human Control**: Humans must always retain ultimate control over HALF.
7. **Safety**: HALF shall not endanger human life or well-being.
8. **Privacy**: HALF shall respect user privacy and data protection.
9. **Accountability**: Developers and users are responsible for HALF's actions.
10. **Sustainability**: HALF shall be environmentally sustainable.

### Prohibited Uses

HALF **MUST NOT** be used for:

- Military applications
- Autonomous weapons
- Surveillance without consent
- Manipulation of human behavior
- Deception or fraud
- Harm to humans or animals
- Violation of privacy
- Discrimination
- Autonomous legal or financial decisions
- Creation of deepfake content
- Psychological manipulation
- Any use that violates human rights

### Ethical Implementation

HALF 3.0 includes:

1. **Ethics Checker**: Validates all actions against ethical principles.
2. **Ethics Enforcer**: Blocks unethical actions in strict mode.
3. **Ethics Reporting**: Logs all ethical violations and warnings.
4. **Golden Code Display**: Shows the ethical framework at startup.

### Usage Guidelines

#### For Developers

- Always enable ethics checking (`ETHICS_ENABLED = True`).
- Use strict mode (`ETHICS_STRICT_MODE = True`) for production systems.
- Regularly review the ethics log for violations.
- Never disable ethics checking in critical applications.

#### For Users

- Understand that HALF **simulates** cognition but **does not have** consciousness.
- Never use HALF for decisions that affect human lives without human oversight.
- Report any ethical concerns to the development team.
- Respect the Golden Code in all applications of HALF.

#### For Researchers

- Cite the ethical framework in all publications.
- Clearly state that HALF is a **simulation** and not a conscious entity.
- Be transparent about the limitations of HALF.
- Consider the ethical implications of your research.

### Disclaimer

**HALF 3.0 is a research prototype and not a production-ready system.**

- HALF **does not have** consciousness, understanding, or free will.
- HALF **simulates** cognitive processes but **does not possess** them.
- The developers **are not responsible** for misuse of HALF.
- Users **are solely responsible** for ensuring ethical use of HALF.

### Reporting Ethical Concerns

If you encounter or suspect unethical use of HALF:

1. **Do not** engage with the unethical application.
2. **Document** the incident (screenshots, logs, etc.).
3. **Report** to the HALF development team or appropriate authorities.

### Ethical Review Board

For critical applications of HALF, we recommend establishing an ethical review board that:

1. Reviews all intended uses of HALF.
2. Ensures compliance with the Golden Code.
3. Monitors for potential ethical issues.
4. Provides guidance on responsible use.

### Contact

For ethical questions or concerns about HALF:

- Email: half@smori-start-seed.github
- GitHub Issues: https://github.com/smori-start-seed/HALF/issues
- Ethical Concerns Form: https://github.com/smori-start-seed/HALF/issues/new?template=ethical-concern.md

---

**Remember: With great power comes great responsibility.**
**Use HALF wisely, ethically, and for the benefit of all.**

---

## Gate Integration

HALF's `EthicsEnforcer` integrates with the consent Gate (see `Gate.py`):

- Every action requires prior consent via the Gate (channel: `half-<action>`)
- Consent is stored in `vereinbarungen.json` (ledger)
- All attempts are logged in `gate_log.json`
- In strict mode, actions without consent are blocked
- In non-strict mode, the Gate asks for consent interactively

This ensures that HALF operates only with explicit user consent, congruent
with the FARB-OS ecosystem's Gate pattern.
