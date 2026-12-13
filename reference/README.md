# Reference Materials

Try ALA in under a minute (Python 3 only, no dependencies):

    python3 reference/validate.py reference/examples/work-order.json
    python3 reference/validate.py reference/examples/report.json
    python3 reference/validate.py reference/examples/gates.json

`examples/` holds the documents from SPEC Appendix D.1. `validate.py` checks
the structural invariants every implementation shares; the full conformance
verifier (SPEC §5) is a separate, stricter instrument.
