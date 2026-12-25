# Engineering governance

## Authority and change boundary

GENESIS-002 covers the public source survey and original procedural documentation only. No compiler provisioning or implementation, fork, runtime integration, behavior tests, private-record processing, unapproved public disclosure, external communication or release promotion. Separate authorization must specify target/ref, scope, permitted side effects, acceptance criteria and review.

A successful historical acceptance is not current authorization. A changed target or revoked approval invalidates an action. Agent agreement cannot replace operator authority; technical dissent is retained in the review. An actual tool permission is necessary but does not itself establish approval. Public/private handoff suspension remains in force; this repository grants no new access.

## Evidence-control matrix

| Label | Required evidence | Does not imply |
|---|---|---|
| source_observed | full upstream commit, path, excerpt scope and source attribution | whole-compiler audit |
| upstream_reported | pinned release/docs/PR, exact scope and date | independent reproduction |
| proposed | versioned specification, inputs and gates | execution |
| documentation_verified | fresh inventory/exact public content/readback | compiler test |
| candidate_implemented | actual code commit and artifact | correctness |
| behavior_qualified | independent expected values, fresh results, limits | production-ready |
| independently_accepted | new reviewer receipt at same revision and target | scope expansion |
| operator_accepted | explicit owner decision with target and scope | unrelated action |

Security: no personal or private correspondence, tokens, environment paths, logs containing secrets or protected records. Scrub only publication copy, preserve private source separately; do not publish private artifacts. Avoid unaudited crypto/TLS or trusted FFI for security decisions, use established validated external digests for provenance. Dependencies are not safe merely because build succeeds. Resource caps, pinned caches, clean workspaces and explicit failure retention are mandatory for later runs.
