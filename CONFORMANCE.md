# ALA Conformance

Mirrors SPEC §5 (normative source). This file answers one question:
**"supports ALA" — to what extent?**

## Levels (core)

| Level | Implements |
|---|---|
| ALA-L1 | three-piece task package; stop-line report |
| ALA-L2 | L1 + three-valued gate readings (UNKNOWN never aggregates into PASS) |
| ALA-L3 | L2 + sign-off tiers + append-only audit chain (SCITT anchoring SHOULD) |
| ALA-L4 | L3 + case law + atrophy (rules carry death conditions) |

Profiles stack their own levels on top (e.g., core ALA-L3 + ALA-Manufacturing-L2).

## Claims

- State the level exactly: "ALA-L2". Attach the verifier transcript.
- Unqualified claims ("supports ALA") are non-conformant marketing.
- Higher levels subsume lower ones; compare only at equal levels.

## Verifying

- Quick structural check: `python3 reference/validate.py <document.json>`
- Full conformance: the public verifier re-runs the published test corpus
  (SPEC §5, Certification process).
