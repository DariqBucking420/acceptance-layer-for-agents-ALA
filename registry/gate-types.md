# Gate-Type Registry

Well-known `gate_id` namespaces. New entries by pull request with a
falsifiable criterion attached; the core editors assign the identifier. Custom,
unregistered gate IDs remain legal but carry no interop weight.

| Gate type | Typical criterion shape | Origin |
|---|---|---|
| coverage | set-inclusion over declared items | ALA-Manufacturing §3 |
| format | rule-list compliance (e.g., six format rules) | worked example D.1 |
| pages | numeric range | worked example D.1 |
| tests | pass-rate equality on a named suite | worked example D.1 |
| diff-domain | path-set containment | worked example D.1 |
| dependency-delta | count equality (zero new) | worked example D.1 |
| data-coverage | window completeness | worked example D.2 |
| scada-crosscheck | unverifiable-value count = 0 | worked example D.2 |
| report-format | template-version pass | worked example D.2 |
