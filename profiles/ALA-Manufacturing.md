# ALA-Manufacturing Profile

**Version:** 1.0.0-draft · **Binds to core:** ALA v1.0.0-draft · **Status:** in register
**Stewardship:** manufacturing domain workgroup (see core SPEC §10, Profile governance).

This profile binds ALA core semantics to plant systems (MES/ERP/Andon) that
employ agents as digital workstations. It is normative where stated; anything
not defined here defers to the core specification.

## Scope

Binds ALA to plant systems (MES/ERP/Andon) employing agents as digital
workstations. Seven bindings:

### 1 Work-order mapping

| MES element | ALA element |
|---|---|
| Work order ID | `work_order_id` (kept as correlation key) |
| Operation / description | `task_package.order` (verbatim; named scope) |
| SOP / process card | `task_package.blueprints` (with hashes) |
| Quality standard references | `task_package.acceptance_criteria` |
| Required-by / due date | Order validity constraint (expiry) |

State machine mapping (MES ↔ ALA):

| MES state | ALA state | Transition rule |
|---|---|---|
| Created | draft | — |
| Released | signed | Released only after sign-off |
| InProgress | running | — |
| Completed | audited / delivered | Only via 10.1.5 writers |
| Held | HOLD | See 10.1.3 |
| Aborted | failed / retired | With stop-line report on file |

### 2 Gate mapping

QC gates and Andon criteria map to ALA gate readings with three-valued
semantics preserved verbatim (core SPEC §3.4). Composite plant criteria map to conjunctive
acceptance; disjunctive rescue is not available.

### 3 UNKNOWN disposition

UNKNOWN maps to MES **HOLD** (suspend). It MUST NOT auto-complete and MUST NOT
auto-stop any physical line. Resume requires an authorized principal (per plant
RBAC) after review of the stop-line report's `unknown_declarations`.

### 4 Stop-line authority

Agents emit stop-line reports; they hold no authority over physical
interlocks. A stop-line report maps to an Andon event (visual/notification;
severity from the gate verdict), never to a PLC trip. The decision to stop a
physical line rests with the Andon gate (plant rule engine plus authorized
human). Rationale: a single false report must not halt a line.

### 5 Write-back boundary

Agents MUST NOT write MES state. Exactly two writers exist: gate scripts
(mechanical, employer-side; §4.5) and signed transitions by authorized
principals. Agents submit reports and readings; the platform changes state.

### 6 Evidence and traceability

Each ALA journal entry (timestamp, hash, pointer-only payload) maps to MES
batch genealogy records. Implementations SHOULD retain the hash chain with
batch records and SHOULD anchor digests to a transparency service (core SPEC §4.2)
when batches cross organizational boundaries.

### 7 Interactivity note (informative)

The same agent may hold two roles: interactive drafting inside an editor (ACP
hosting) and governed production inside the plant (this profile). Dispatch is
never carried by ACP; ACP provides editor-side seats only.
