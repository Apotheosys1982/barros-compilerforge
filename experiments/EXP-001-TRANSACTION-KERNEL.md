# EXP-001 | Pure transaction-validation kernel

Pre-registered December 25, 2026. Status: proposed / execution not authorized in Genesis. Contract: [COMPUTATIONAL-CONTRACT.md](../specifications/COMPUTATIONAL-CONTRACT.md), input/output schema and [fixtures.json](fixtures.json).

**Question.** Can an independently implemented Blood kernel preserve deterministic validation and produce a useful, measurable computation/verification benefit against an existing JS reference on identical synthetic data?

**Reference.** Derive independent expected status from contract rule precedence and exact fixtures. A later approved implementation should use an existing or independently written JavaScript reference; verify oracle manually before either implementation. Do not treat candidate agreeing with itself as correctness.

**Candidate.** Small independently implemented Blood pure classifier, no actual claims, transactions, model, host services or network. Baseline Blood v0.0.23 full SHA in UPSTREAM.md. Isolate worktree and cache. Compare native dev/release and only later freestanding Wasm wrapped through compatible JS adapters; compare to equivalent JS native/browser execution where appropriate, not dissimilar platforms.

**Validation.** Known-answer valid and invalid cases, duplicate precedence over stale/mismatch, stale precedes mismatch, unauthorized simulated result, numeric boundaries, invalid key types, deterministic repetition, input immutability. Add randomized bounded fixtures with oracle; retain seed and failure. Use current operator-approved scope; no live system.

**Metrics.** Semantic parity mandatory. 15 timed samples minimum per configuration after five warmups; interleave baseline and candidate, report median and dispersion, actual work per iteration and complete allocation/buffer/bridge costs. Cold first build and module load separately, raw/compressed sizes, memory where measurable. Pre-register benefit threshold and representative input volumes before execution. Suggested provisional threshold: at least 10% lower p50 complete workflow time OR 20% smaller shipped module with no material p95 regression, with documented dispersion; not a claimed improvement or accepted production threshold. Hold if confidence insufficient.

**Stop.** Any output mismatch, undeclared effect, hidden fallback, resource-budget breach or unsupported target; no further benchmark until fixed. If parity but no useful gain, retain research; do not migrate. Report status per G0–G5 and exact output hashes/counterexamples.
