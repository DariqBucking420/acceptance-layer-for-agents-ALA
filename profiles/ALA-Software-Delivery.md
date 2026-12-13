# ALA-Software-Delivery Profile

**Version:** 1.0.0-draft · **Binds to core:** ALA v1.0.0-draft · **Status:** in register
**Stewardship:** software-delivery domain workgroup (see core SPEC §10, Profile governance).

This profile binds ALA core semantics to software pipelines: issue trackers,
CI/CD systems, and code-review platforms employing coding agents. It is
normative where stated; anything not defined here defers to the core
specification.

## Scope

Applies wherever an organization delegates software work to agents: defect
fixes, features, refactors, migrations, documentation, and review assistance.

## 1. Work-order mapping

| Pipeline element | ALA element |
|---|---|
| Issue / ticket ID | `work_order_id` (correlation key) |
| Ticket body + acceptance checklist | `task_package.order` (named scope) |
| Design doc / spec / API contract | `task_package.blueprints` (with hashes) |
| Acceptance checklist items | `task_package.acceptance_criteria` |
| Branch or path set | `conflict_domain` (monorepo: subdirectory-scoped) |
| Sprint / due date | order validity constraint |

## 2. Gate mapping

CI checks map to ALA gate readings, three-valued semantics preserved:

| Pipeline check | ALA gate |
|---|---|
| Test suite pass rate | `tests` gate |
| Lint / format compliance | `format` gate |
| Diff touches only declared domain | `diff-domain` gate |
| No new unapproved dependencies | `dependency-delta` gate |
| Build success | `build` gate |
| Security scan findings | `security-scan` gate |

Composite criteria map to conjunctive acceptance (core SPEC §3.4).

## 3. UNKNOWN disposition

UNKNOWN maps to **HOLD**: retry-quarantine, never auto-merge. A failing
infrastructure step, a flaky test observed in the verifier transcript, or a
missing external service yields UNKNOWN, not FAIL. Merge is blocked until the
UNKNOWN resolves or an authorized principal overrides with recorded rationale.

## 4. Stop-line authority

Agents emit stop-line reports; they hold no authority over merge, deploy, or
release. The decision chain: **agent = implementer/reporter; review/merge =
arbiter (human or protected-branch gate script); deploy = executor (CI with
protected credentials)**. A coding agent must never be able to merge to a
protected branch or trigger a production deployment from its own report.

## 5. Write-back boundary

Agents MUST NOT: push to protected branches, close issues as complete, approve
their own pull requests, trigger releases, or modify CI configuration outside
the declared conflict domain. Agents MAY: open pull requests, post reports and
gate readings, comment with evidence.

## 6. Evidence and traceability

Each ALA journal entry maps to the CI run record and pull-request checks.
Implementations SHOULD bind reports to signed commits (e.g., Sigstore) and
SHOULD anchor journal digests to a transparency service (core SPEC §4.2) so
that acceptance evidence composes with software supply-chain attestations
(SLSA-style provenance).

## 7. Interactivity note (informative)

The same coding agent may draft interactively in an editor (ACP hosting) and
produce under governance in the pipeline (this profile). Local edits are
ungoverned drafts; only pipeline-routed work orders carry acceptance weight.
Dispatch is never carried by ACP.
