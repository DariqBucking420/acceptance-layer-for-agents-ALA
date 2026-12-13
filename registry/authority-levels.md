# Authority-Level Registry

Normative definitions live in core SPEC §4.1 and §4.1.1; this registry fixes
the identifiers used in transports and profiles.

| Identifier | Definition | Delegable into scope envelopes? |
|---|---|---|
| L1-mechanical | gate-scriptable judgment; batch-signable | yes |
| L1p-scoped | pre-signed scope envelope (SPEC §4.1.1) | n/a (is an envelope) |
| L2-judgment | human decision; machine advice permitted | never |
| L3-constitutional | criteria constants; sign-off itself | never |

A profile MUST reference these identifiers; it MUST NOT define new authority
levels (it may tighten, never loosen).
