# Evidence-Type Registry

Values for `evidence_chain[].type` (core SPEC §3.3, report schema).

| Type | Payload | Notes |
|---|---|---|
| artifact-hash | sha16 digest of the produced artifact | default; always present |
| receipt | upstream service receipt digest | for anchored chains |
| transcript | verifier transcript reference | conformance claims (SPEC §5) |
| pointer | external reference with hash | anything not embeddable |
