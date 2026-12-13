# Acceptance Layer for Agents (ALA)

**Version:** 1.0.0-draft (skeleton) · **First public release**, 2026-12-13.
**Provenance:** distilled from a production implementation that has run 106+ governed batches (Appendix A); hardened by external review before publication.
**Authors:** Bernie Xiong (TTG-LINE)
**License:** MIT (this specification) · Status: draft (skeleton).
**Tagline:** *The SLA for the agent era — measured not in uptime, but in evidence.*

---

## 0. Abstract

MCP gives agents hands. ACP gives agents seats. **ALA gives agents promises.**

ALA standardizes the last unstandardized boundary in the agent stack: the
**employment boundary between an organization and the AI labor it deploys** —
how work is commissioned, how results are accepted, and how every step leaves
evidence — in any domain where organizations delegate work to agents. It is a *governance* protocol, not an integration protocol: it does
not care how an agent thinks; it defines what counts as done.

## 1. Introduction

Industry data (Anthropic, 2026): AI already performs ~60% of coding work,
yet full delegation ("assign and walk away") holds at only 0–20%. *The gap
is not capability — it is trust, tooling, and workflow.* Every enterprise
building agent fleets currently re-invents the same four things: task
commissioning, human approval, acceptance verification, and audit. ALA
standardizes all four, so any employer can govern any agent, and every
agent can prove itself to any employer.

**Scope.** ALA governs the acceptance boundary for any delegated agent work, regardless of domain — software, documents, media, quantitative research, industrial operations, or any other work an organization commissions from an agent. Domain bindings (profiles, §10) adapt the semantics to host platforms; they do not limit applicability. The absence of a profile for a domain imposes no restriction: the core protocol applies as written.

ALA is deliberately neutral about the worker: any CLI, IDE plugin, agent
runtime, or ACP-speaking agent may be employed. The protocol was distilled
from a production reference implementation: a factory that has run 100+
governed batches with an append-only evidence ledger (Appendix A).

## 2. Terminology

- **Principal / PO** — the human with sign-off authority. The sole physical
  entry of authorization. Machines may draft; never approve.
- **Worker** — an executable capability (CLI agent, IDE plugin, MCP tool,
  container runtime). Black-box: the employer sees outputs, not internals.
- **Work Order** — one commissioned unit of work. Immutable once signed.
- **Task Package** — the three-piece payload carried by a work order.
- **Stop-Line Report** — the worker's mandatory statement at halt: what was
  done, the readings, what failed — timestamped, fingerprinted, and free of
  prediction.
- **Gate Reading** — a machine-checkable acceptance measurement, three-valued.
- **UNKNOWN** — a third truth value; never aggregates into PASS.
- **Case Law / Atrophy** — failures become precedents; every rule is born with
  its death conditions.

## 3. Core Model

### 3.1 The Three-Piece Task Package
1. **Order** — what to do, with explicit boundaries (named files, named scope;
   anything unnamed is parked, never improvised).
2. **Blueprints** — the specifications the output must match.
3. **Acceptance Criteria** — falsifiable, machine-checkable verdicts (which
   reading, what value counts as done).

### 3.2 Work Order Lifecycle
`draft → signed → (queued) → active → green → audited → delivered`,
with `hold` / `failed` / `retired` as exceptional states. Canonical state tokens
are defined in §3.5.
Concurrency (optional): orders queue at a worker's slot cap; same-scope orders
serialize; each order declares a conflict domain (default: whole project).
Partial red never swallows a batch: red items stop, green items proceed —
readings are reported as-is.

### 3.3 The Stop-Line Report
A worker must halt and report when: (a) criteria are met; (b) a criterion is
provably unreachable; (c) a stop condition triggers. The report is
append-only, carries timestamp + fingerprint, and **never predicts** — it
records. "Expected" values are prohibited; readings are facts.

### 3.4 Gate Readings and Three-Valued Acceptance

Acceptance is **mechanical verification of artifacts**, never self-report:
gates inspect the produced artifact (content + hash), not the worker's
description of it.

Acceptance semantics are **conjunctive over independent gates**: an order is
accepted iff *every* gate reads PASS. ALA's aggregation policy is deliberately
more conservative than strong Kleene K₃ — **disjunctive rescue is forbidden
in acceptance** (K₃ would allow T∨U=T; ALA does not use disjunction in
acceptance semantics at all):

| Gate₁ \ Gate₂ | PASS | FAIL | UNKNOWN |
|---|---|---|---|
| **PASS** | PASS | FAIL | **UNKNOWN** |
| **FAIL** | FAIL | FAIL | FAIL |
| **UNKNOWN** | **UNKNOWN** | FAIL | **UNKNOWN** |

Or-combinations of gates MAY be used for advisory alerting only; an
order's acceptance verdict is never derived from a disjunction.
**UNKNOWN never aggregates into PASS — including through disjunction.**

### 3.5 Canonical State Machine

Every work order traverses exactly this state set. State names are normative,
locale-independent tokens: transport, conformance, and interop use them
verbatim; display layers MAY translate them, never redefine them.

| State | Meaning |
|---|---|
| `draft` | created, not yet signed |
| `signed` | PO-signed; awaiting execution |
| `queued` | waiting for a worker slot or conflict serialization |
| `active` | executing |
| `green` | stop-line report met criteria; awaiting audit |
| `hold` | suspended (UNKNOWN disposition or explicit suspend) |
| `audited` | audit passed |
| `delivered` | accepted; terminal |
| `failed` | criteria unmet or provably unreachable; returns to judgment |
| `retired` | adjudicated closure with record; terminal |

Transitions: `draft —sign→ signed`; `signed —slot→ queued | active`;
`queued —slot free→ active`; `active —criteria met→ green |
—unmet/unreachable→ failed | —stop condition→ hold`; `green —audit pass→
audited | —audit fail→ failed`; `audited —delivery→ delivered`;
`failed —rework→ signed`; `hold —resume→ active | —rework→ signed`;
`any —adjudicated closure→ retired`. Vendor-defined states are
non-conformant.

**Consistency invariants (normative).**
1. A work order MUST NOT enter `audited` or `delivered` while any mandatory
   gate reads FAIL or UNKNOWN.
2. A stop-line report MUST NOT declare a criterion met while its gate reading
   says otherwise; on conflict the gate reading wins and the report's claim
   is void.
3. A conformance claim (§5) MUST NOT cite a verifier transcript containing
   FAIL/UNKNOWN verdicts for criteria it claims as met.

## 4. Governance Extensions

### 4.1 Sign-off
Three tiers: **L1 mechanical** (gate-scriptable — batch-signable),
**L2 judgment** (advice permitted, decision human), **L3 constitutional**
(criteria constants, sign-off itself — never delegated; no trial period exists
at this tier).

### 4.1.1 Scoped Pre-Authorization (L1′)
To keep sign-off from becoming the bottleneck, a Principal MAY pre-sign a
**scope envelope**: an explicit tuple of (file domain, allowed models, risk
budget, validity window). Work orders falling entirely within a live envelope
execute automatically at L1 and are batch-reported; any order that would
breach the envelope — scope, model, budget, or expiry — escalates to L2 human
judgment. High-risk operations and changes to governance rules themselves can
never be placed inside an envelope. Envelopes are signed, journaled, and
revocable; revocation takes effect on the next work order, never retroactively.

This principle is aligned with the WIMSE working-group draft
`draft-klrc-aiagent-auth` §10.7: *a person's confirmation inside an agent client
is not, by itself, authorization.* ALA makes that principle a conformance
requirement, not a recommendation.

### 4.2 Audit Chain
Append-only journal: every sign-off, gate reading, failure, and adjudication is
one entry (timestamp + hash + pointer-only content). History is never
rewritten; unpushed lines may be corrected forward by annotated amendment;
pushed history is immutable.

**Threat model (normative).** The chain assumes an honest-but-cautious ledger
operator: entries are hash-chained and anchored on push, but signing keys
reside on the employer's infrastructure. Against a high-privilege adversary on
that infrastructure, implementations SHOULD anchor journal digests into an
external transparency service (e.g., SCITT, RFC 9943) at L3 conformance —
trusted timestamps and anti-rollback then come from anchoring, not from local
discipline. On any anchoring mismatch, the journal MUST be treated as
compromised: all acceptance HALTs until adjudicated. Append-only is a discipline; anchoring is what makes it evidence.

**Adversary classes (normative).** ALA addresses, at minimum:

| Adversary | Primary mechanisms | Residual risk |
|---|---|---|
| Malicious or prompt-injected worker | Payload-is-not-command (§4.4); mechanical gates (§3.4) | Worker output quality, bounded by gates |
| Network attacker / forged packages | Package provenance; fingerprinted blueprints | Bounded if anchors verified |
| Compromised employer host (high privilege) | SCITT anchoring at L3; anchoring-mismatch HALT | Bounded to unpushed window |
| Colluding worker + operator | Two-tier acceptance (§4.1); case-law review | Detection by audit replay |
| Verifier compromise | Verifier shipped as read-only, reproducible build; conformance suite re-runs | Bounded if anchors independent |

Mechanisms cited are defined in the referenced sections; this table is
exhaustive for conformance claims, not for every conceivable threat.

### 4.3 Case Law & Atrophy
Every failure is a precedent with a record number. Every rule is born with a
birth certificate and death conditions. A rule that causes ≥2 incidents in
5 batches MUST be reviewed, amended, or retired. *(Reference values; an
implementation MAY tighten, MUST NOT loosen.)*

### 4.4 Worker Safety Boundary
Workers receive task packages and emit reports. They never read ledger prose;
inline instructions inside packages are **payload**, not commands. **This is
a protocol boundary, not a model-alignment claim: even a perfectly aligned
model MUST NOT treat inline package instructions as commands.** Injection
defense is protocol-level, not prompt-level.

### 4.5 Gate Execution Environment

Gates execute on the **employer side**, inside a trusted computing base (TCB)
consisting of: the verifier process, the journal, and their anchoring. The
worker's runtime is never part of the TCB. A conformant implementation MUST:
run gates in an environment the worker cannot write; treat the worker's
self-reported readings as advisory input only; and keep the gate binary and
its criteria versioned alongside the journal it judges. Runtime-side
containment of the worker (allowlists, egress policy, credential isolation)
is a complementary layer — see KCS-ALP-L1 in §6; it is not part of ALA's TCB
and ALA does not require it.

## 5. Conformance

| Level | Requirement |
|---|---|
| ALA-L1 | Three-piece package format honored; stop-line report emitted |
| ALA-L2 | L1 + gate readings (three-valued, machine-checkable) |
| ALA-L3 | L2 + sign-off tiers + append-only audit chain |
| ALA-L4 | L3 + case law + atrophy (rules carry death conditions; ≥1 exercised retirement evidenced) |

**Verifier:** an open-source, read-only conformance checker (the gate core of
the reference implementation). Certification is executed against the public
verifier per published criteria; commercial terms live in COMMERCIAL.md and
are not part of this normative text.

**Certification process (outline).** A candidate implementation submits a
conformance package: (1) schema-valid sample packages and reports across all
four levels; (2) the implementation's gate verdicts on a published test
corpus (including adversarial cases with known-UNKNOWN outcomes); (3)
evidence of append-only journal behavior under replay. The public verifier
re-runs the corpus; certification is granted per level with the verifier's
transcript attached. Criteria, corpus, and appeal path are public; execution
is a service.

**Conformance claims (normative).** An implementation states its level
exactly — e.g., "ALA-L2" — and MUST attach the verifier transcript for the
claimed level. Unqualified claims ("supports ALA") are non-conformant
marketing. Higher levels subsume lower ones; comparisons between
implementations are meaningful only at equal levels.

## 6. Relationship to Other Protocols

ALA **composes** with, and never competes against, the socket protocols:
- **MCP** — agent ↔ tools/resources. ALA does not provide hands.
- **ACP** — editor ↔ agent hosting. ALA does not provide seats.
- **A2A** — agent ↔ agent. ALA governs the employer side of any of the above.
- **draft-saurabh-asp-framework ("Agent Settlement Protocol")** — a
  *settlement/billing* layer. ALA deliberately does not define settlement,
  funds movement, or pricing; the two are complementary, not overlapping.
- **draft-zheng-a2c-agent-contract ("A2C")** — a contract layer for
  agent↔agent delegation with provider-published verifiers. A2C carries
  contracts between agents; ALA is employer-side: sign-off tiers, case law,
  and evidence chains that survive organizational audit.
- **draft-stone-vcap ("VCAP")** — verified commerce with escrow settlement and
  independent verifiers. VCAP decides *whether to pay*; ALA decides *what
  counts as done* — the verification semantics are combinable, and ALA's
  gate model can serve as a VCAP-compatible verification engine.
- **draft-klrc-aiagent-auth (WIMSE WG)** — identity & authorization for agents;
  §10.7's "local UI confirmation is not authorization" is cited in §4.1 as an
  alignment anchor.

**KCS-ALP-L1 (Agent Lockdown Profile)** — a fail-closed interoperability profile
for agent runtimes: minimum gates, minimum evidence surface, offline-verifiable
Evidence Packs, and the design intent "receipts, not promises." ALP-L1 and ALA
are **complementary layers, not competitors**: ALP-L1 proves *controls were
enforced while the agent ran* (what it was prevented from doing); ALA proves
*deliverables were accepted over time* (what was produced, who signed, on what
evidence). An ALP-L1-conformant runtime is a valid execution substrate for
ALA-governed work. One constrains the worker in the chair; the other judges
what comes off the line.

**Agent audit trail (draft-sharif-agent-audit-trail)** — a logging format for
autonomous agent actions (individual I-D). Adjacent to ALA §4.2; ALA's audit
chain adds sign-off tiers and case law on top of raw action logging.

**SCITT (RFC 9943) + agent action receipts** — an append-only transparency log
for signed statements. ALA's audit chain MAY anchor its journal into a SCITT
transparency service; the primitives are the same, the anchoring is optional.

**Differentiation in one line:** the acceptance space has contract formats
(A2C), settlement pipes (ASP/VCAP), runtime lockdown profiles (ALP-L1),
action-log formats (GAR), transparency logs (SCITT), and identity layers
(WIMSE) — ALA is the only entry that is *employer-side governance*:
transport-agnostic, judgment-tiered, case-law-driven, and evidenced for
post-hoc audit.

## 7. Versioning & Governance

Spec evolves by **amendment** (new version, old frozen), never by silent edit.
Stewardship intent: transfer to a neutral foundation once **three independent
employers interoperate AND a certification committee with public criteria is
formed**. Until then: public repo, MIT, issues open — with one rule inherited from the reference implementation: every claim
carries a reading, or it is not a claim.

## 8. Minimal Schemas (normative)

Three JSON Schemas; field names and optionality are binding for conformance.

### 8.1 work-order.schema.json
```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "ALA Work Order",
  "type": "object",
  "required": ["work_order_id", "issuer", "worker_ref", "task_package", "stop_line_policy", "conflict_domain"],
  "properties": {
    "work_order_id": {"type": "string", "pattern": "^[a-z0-9_-]+$"},
    "issuer": {"type": "string", "description": "Principal identifier; MUST be a human sign-off authority"},
    "worker_ref": {"type": "string", "description": "Worker identity (CLI path, ACP registry id, or adapter id)"},
    "task_package": {
      "type": "object",
      "required": ["order", "blueprints", "acceptance_criteria"],
      "properties": {
        "order": {"type": "string", "description": "What to do; explicit named scope. Anything unnamed is parked, never improvised."},
        "blueprints": {"type": "array", "items": {"type": "object", "required": ["ref"], "properties": {"ref": {"type": "string"}, "hash": {"type": "string"}}}},
        "acceptance_criteria": {"type": "array", "minItems": 1, "items": {"$ref": "#/$defs/criterion"}}
      }
    },
    "stop_line_policy": {"type": "string", "enum": ["on_criteria_met", "on_unreachable", "on_stop_condition"]},
    "conflict_domain": {"type": "string", "default": "project-root", "description": "File-set this order touches; overlapping domains serialize"},
    "status": {"type": "string", "enum": ["draft","signed","queued","active","green","hold","audited","delivered","failed","retired"], "description": "canonical state token (§3.5); optional at issuance"}
  },
  "$defs": {
    "criterion": {
      "type": "object",
      "required": ["id", "reading", "target"],
      "properties": {
        "id": {"type": "string"},
        "reading": {"type": "string", "description": "Machine-checkable measurement name"},
        "target": {"type": "string", "description": "The value that counts as done; MUST be falsifiable"},
        "gate": {"type": "string"}
      }
    }
  }
}
```

### 8.2 report.schema.json
```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "ALA Stop-Line Report",
  "type": "object",
  "required": ["order_ref", "readings", "produced_at", "signature"],
  "properties": {
    "order_ref": {"type": "string"},
    "readings": {"type": "array", "items": {"type": "object", "required": ["criterion_id", "value"], "properties": {"criterion_id": {"type": "string"}, "value": {"type": ["string", "number", "null"]}}}},
    "evidence_chain": {"type": "array", "items": {"type": "object", "required": ["artifact_hash"], "properties": {"artifact_hash": {"type": "string"}, "ref": {"type": "string"}}}},
    "environment": {"type": "object"},
    "unknown_declarations": {"type": "array", "items": {"type": "string"}, "description": "Criteria provably unverifiable this run; MUST NOT be reported as PASS"},
    "failure_notes": {"type": "array", "items": {"type": "string"}},
    "produced_at": {"type": "string", "format": "date-time"},
    "signature": {"type": "string", "description": "Fingerprint of this report; append-only ledgers record, never predict"}
  }
}
```

### 8.3 gate.schema.json
```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "ALA Gate Reading",
  "type": "object",
  "required": ["gate_id", "decision", "rationale"],
  "properties": {
    "gate_id": {"type": "string"},
    "decision": {"type": "string", "enum": ["PASS", "FAIL", "UNKNOWN"]},
    "rationale": {"type": "string"},
    "artifact_hash": {"type": "string"},
    "appeal_path": {"type": "string", "description": "Human adjudication route for this reading"}
  }
}
```

## 9. Extension Points

The core protocol MUST stay implementable by a small team in a small number of
sittings: three-piece packages, three-valued gates, stop-line reports, sign-off
tiers. Everything organization-specific — governance policies, risk budgets,
domain vocabularies — MUST be expressible as extensions or configuration, never
as core edits. A conformant implementation accepts a core-conformant package
even when it does not understand an extension: **extensions fail UNKNOWN, never
PASS.**

## 10. Profiles

ALA semantics are domain-neutral. A **profile** binds them to a class of host platforms. Profiles are bindings, not boundaries: ALA itself remains applicable to every domain, whether or not a profile exists for it. Profiles published in this document are normative; platform-specific extensions beyond a profile follow §9. Profiles are added to the registry (§10.1) by amendment; profiles for other host classes — knowledge-work platforms, creative pipelines, research infrastructure — follow the same mechanism and may be added by amendment.

**Profile governance (normative).** (1) *Naming:* profiles are titled `ALA-<domain> Profile` (e.g., ALA-Manufacturing, ALA-Financial). (2) *Conformance:* each profile defines its own conformance levels, stacked on the core levels — e.g., core ALA-L3 plus ALA-Manufacturing-L2. (3) *Stewardship:* a profile is maintained by a domain workgroup (the implementation-guide model of HL7 FHIR); the core editors publish the registry of in-register profiles, and every profile MUST declare the core version it binds to. The registry (§10.1) lists in-register and planned profiles with their binding core versions.

### 10.1 Profile Registry

The machine-readable registry with allocation rules lives in `registry/profiles.md` (source of truth); the table below mirrors it.

| Profile | Document | Status |
|---|---|---|
| ALA-Manufacturing (MES/Andon binding) | [profiles/ALA-Manufacturing.md](profiles/ALA-Manufacturing.md) | in register, v1.0.0-draft |
| ALA-Financial | — | planned (first customer pilot) |
| ALA-Software-Delivery | [profiles/ALA-Software-Delivery.md](profiles/ALA-Software-Delivery.md) | in register, v1.0.0-draft |
| ALA-Healthcare | — | deferred |

---

### Appendix A — Reference Implementation (production evidence)
TTG-Line Controller: 106+ governed batches; engine journal with 103 append-only
entries; 22 injection attack patterns registered, zero breaches; gates have also rejected orders issued by the system's own maintainers (case M-443). Case law: 352+ precedent entries;
exercised rule retirements: 1 (order-lint-checklist v1, retired via
CLOSED-SUPERSEDED with pointer to successor); batch-review trigger (≥2
incidents / 5 batches): not yet exercised. **Auditability:** the conformance verifier re-runs against any exported ledger slice; ledger excerpts are shareable under NDA for due diligence.

### Appendix B — Repository Notes (non-normative)

**License:** MIT (this specification). Verifier reference code ships under MIT.
**How to cite:** *Acceptance Layer for Agents (ALA), v1.0.0-draft, TTG-LINE, 2026.*
**Contributing:** Issues and PRs welcome; changes enter via amendment (new version,
old frozen), never by silent edit.
**Status:** draft (skeleton). The normative core — three-valued gates,
the stop-line report, sign-off tiers, the audit chain — is stable; schemas,
the verifier, and the conformance suite evolve in public.
**Repository:** https://github.com/DariqBucking420/acceptance-layer-for-agents-ALA

### Appendix C — Worked Examples (informative)

Two domain examples follow. The mechanics are identical in every domain; only
the vocabulary differs.

#### C.1 Software change

Work order:
```json
{
  "work_order_id": "w-fix-234",
  "issuer": "po:principal-1",
  "worker_ref": "cli:claude-code",
  "task_package": {
    "order": "Fix defect #234 in the payment retry path. Scope: src/payments/** only.",
    "blueprints": [{"ref": "spec/retry.md", "hash": "sha16:41ce..07"}],
    "acceptance_criteria": [
      {"id": "c1", "reading": "test_pass_rate", "target": "100% on payments suite"},
      {"id": "c2", "reading": "diff_domain", "target": "touches only src/payments/**"},
      {"id": "c3", "reading": "dependency_delta", "target": "0 new dependencies"}
    ]
  },
  "stop_line_policy": "on_criteria_met",
  "conflict_domain": "src/payments/"
}
```

Stop-line report (excerpt):
```json
{
  "order_ref": "w-fix-234",
  "readings": [
    {"criterion_id": "c1", "value": "100% (41/41)"},
    {"criterion_id": "c2", "value": "clean"},
    {"criterion_id": "c3", "value": "+1 dependency: left-pad"}
  ],
  "unknown_declarations": [],
  "produced_at": "2026-12-13T15:00:00Z",
  "signature": "sha16:9a02..44"
}
```

Gate readings: tests PASS; diff scope PASS; dependency delta FAIL (one
unapproved dependency). Verdict: not accepted. The dependency is removed and
the order resubmitted; the second pass reads all PASS and the change is
signed.

#### C.2 Factory production

Work order (under the ALA-Manufacturing profile):
```json
{
  "work_order_id": "w-qc-112",
  "issuer": "po:line-supervisor",
  "worker_ref": "runtime:plant-agent",
  "task_package": {
    "order": "Analyze shift sensor logs and produce the defect-cause report. Scope: line 3, current day only.",
    "blueprints": [{"ref": "specs/qc-report.md", "hash": "sha16:8bd1..3f"}],
    "acceptance_criteria": [
      {"id": "c1", "reading": "data_coverage", "target": "all 3 shifts present"},
      {"id": "c2", "reading": "scada_crosscheck", "target": "0 unverifiable values"},
      {"id": "c3", "reading": "report_format", "target": "template v2 pass"}
    ]
  },
  "stop_line_policy": "on_stop_condition",
  "conflict_domain": "line3/shift-logs/"
}
```

Stop-line report (excerpt):
```json
{
  "order_ref": "w-qc-112",
  "readings": [
    {"criterion_id": "c1", "value": "2/3 shifts (shift 2 absent: sensor outage 14:00-16:00)"},
    {"criterion_id": "c2", "value": "clean for shifts 1 and 3"},
    {"criterion_id": "c3", "value": "pass"}
  ],
  "unknown_declarations": ["shift-2 window unrecoverable this run"],
  "produced_at": "2026-12-13T22:10:00Z",
  "signature": "sha16:c7d0..19"
}
```

Gate readings: coverage UNKNOWN (window missing); crosscheck PASS; format
PASS. Verdict: not accepted. Per the ALA-Manufacturing profile (UNKNOWN disposition), UNKNOWN maps to MES HOLD: the
report is suspended, the physical line is unaffected, and an authorized
principal reviews the missing window. Acceptance resumes when the window is
backfilled and the gate reads PASS.

### Appendix D — Deployment Patterns (informative)

Two illustrative patterns follow; they are examples of ALA deployment, not its extent. Any domain may adopt the core protocol directly.

**Pattern 1 — Governed knowledge-work factory (reference implementation).**
TTG-Line Controller: projects, craft packages, queues, phases, and the audit
chain as one system. Suitable for software, bid documents, media, and
quantitative research production.

**Pattern 2 — Agent as a digital workstation under plant systems.**
Industrial and enterprise schedulers (MES/ERP) manage agents as first-class
workstations alongside human ones:

| Plant world | ALA element |
|---|---|
| Work order | Work order |
| SOP / process card | Blueprints |
| Quality standard | Acceptance criteria |
| Foreman sign-off | Sign-off |
| Andon cord | Stop-line report |
| Work-order dispatch | ALA work order + runtime binding (companion profile) |
| Quality inspection | Gate readings |
| Traceability | Audit chain |

In this pattern the plant system dispatches governed work orders through a runtime binding and monitors state; it never needs to know which model or vendor the agent is. ACP's role is limited to editor-side hosting; it carries no plant dispatch semantics. Tool access (OPC-UA,
REST, MQTT, enterprise SDKs) is out of ALA's scope and delegated to tool
layers such as MCP. ALA contributes only the acceptance boundary: what counts
as done, who signed, and where the evidence lives.

Normative bindings for this pattern are defined in the ALA-Manufacturing profile (§10.1 registry).
