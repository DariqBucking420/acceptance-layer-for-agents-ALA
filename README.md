# ALA — Acceptance Layer for Agents

**The SLA for the agent era — measured not in uptime, but in evidence.**

MCP gives agents hands. ACP gives agents seats. **ALA gives agents promises.**

ALA is an open protocol (MIT) for the last unstandardized boundary in the agent
stack: how an organization commissions work from AI labor, accepts the results,
and leaves evidence for every step. It does not care how an agent thinks; it
defines **what counts as done**.

- 📄 Spec: [SPEC.md](SPEC.md) — core model (three-piece packages, three-valued
  gates, stop-line reports) + governance extensions (sign-off tiers, audit
  chain, case law & atrophy) + conformance levels L1–L4, minimal JSON schemas, and a normative industrial
  binding profile for MES/Andon integration (§10.1).
- 🧰 Schemas: [schemas/](schemas) — work order / stop-line report / gate reading.
- 🏭 Reference implementation: TTG-Line Controller —
  a production factory that has run 106+ governed batches; its gates have also rejected orders issued by the maintainers themselves (case M-443).
**Repository layout**

- `SPEC.md` — the core protocol (governance model, conformance levels, schemas).
- `profiles/` — industry and platform bindings (ALA-Manufacturing first; see registry in SPEC §10.1).
- `schemas/` — JSON Schemas for work orders, stop-line reports, gate readings.

- 🧭 Ecosystem position: composes with MCP (hands), ACP (seats), A2A (peers),
  SCITT (transparency logs), and runtime lockdown profiles — it is the
  employer-side governance layer.

**Status:** v1.0.0-draft (skeleton). The core semantics are normative; schemas and the verifier evolve in public.

**License:** MIT (specification and reference verifier).

**How to cite:** *Acceptance Layer for Agents (ALA), v1.0.0-draft, TTG-LINE, 2026.*

Maintained by **Bernie Xiong** (University of Melbourne · TTG-LINE).
