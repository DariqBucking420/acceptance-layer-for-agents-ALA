# Changelog

All notable changes to ALA. Versions are frozen at release; entries are
append-only, matching the audit culture the protocol describes.

## v1.0.0-draft — 2026-12-13 (first public release)

- Core model: three-piece task package; work-order lifecycle with optional
  queueing and conflict domains; stop-line reports; three-valued gate
  readings (UNKNOWN never aggregates into PASS, disjunctive rescue forbidden
  in acceptance).
- Governance extensions: sign-off tiers L1/L2/L3 + scoped pre-authorization
  L1′ (§4.1.1); append-only audit chain with threat model and SCITT anchoring
  guidance at L3 (§4.2); case law & atrophy (§4.3); payload-is-not-command
  worker safety boundary (§4.4).
- Conformance levels ALA-L1..L4 with an open-source, read-only verifier.
- Relationship map (§6): MCP, ACP, A2A, settlement-ASP, A2C, VCAP, WIMSE
  alignment, KCS-ALP-L1 complementarity, GAR/SCITT adjacency.
- Minimal JSON Schemas for work orders, stop-line reports, gate readings.
- Extension-point principle (§9).
- Threat model expanded: adversary-class table (worker / network / host /
  collusion / verifier compromise) with mechanisms and residual risk (§4.2).
- Gate execution environment: employer-side TCB definition; worker runtime
  explicitly outside the TCB (§4.5).
- Certification process outline: conformance package, public test corpus,
  verifier transcript (§5).
- Appendix C: worked examples in two domains (software change; factory production under the industrial profile) with end-to-end JSON.
- Appendix D: deployment patterns, including agents as digital workstations
  under plant schedulers (MES/ERP).
- Profiles framework (§10) with the first normative profile:
  Industrial/MES-Andon binding (§10.1) — work-order and state-machine mapping,
  three-valued gate mapping, UNKNOWN-to-HOLD disposition, stop-line authority
  boundary, write-back boundary, evidence mapping, ACP role clarification.
- Profile governance rules: naming (`ALA-<domain> Profile`), stacked per-profile conformance levels, domain-workgroup stewardship with core-version binding (§10).
- Repository layout: core SPEC + `profiles/` directory; ALA-Manufacturing
  published as the first standalone profile document (registry in §10.1).
- Canonical state machine (§3.5): ten normative states, transition table; vendor-defined states non-conformant.
- Conformance claims (§5): exact-level claims with verifier transcripts; unqualified claims non-conformant.
- `registry/` — profiles, gate-types, evidence-types, authority-levels registries (IANA-style allocation).
- `reference/` — example documents + zero-dependency validator.
- ALA-Software-Delivery profile in register (profiles/ALA-Software-Delivery.md):
  work-order/gate mapping for CI pipelines, UNKNOWN-to-HOLD (retry quarantine),
  merge/deploy authority separation, write-back boundary, evidence binding to
  signed commits and supply-chain attestations.
- Consistency invariants (§3.5): no audited/delivered under FAIL/UNKNOWN;
  gate readings override report claims; transcripts with FAIL/UNKNOWN cannot
  back conformance claims.
- `status` field (canonical state enum) added to the work-order schema.
- `CONFORMANCE.md` — levels, claims, verification mirror of SPEC §5.
