---
name: compiler-security-review
description: Evaluate security boundaries and supply-chain risks for a specific proposed compiler task.
---

# CompilerSecurityReview

Status: **documented procedure; not executed, installed, independently qualified or operator-accepted**. Version 0.0.1. The governing authority and scope are AGENTS.md; do not infer new permissions from this skill.

## Activation conditions
When assessing a compiler, dependency, runtime adapter or release change; documentation only under Genesis.

## Required inputs
Pinned versions, dependency tree/license, threat model scope, host effects/FFI, security policy, artifact and data boundary.

## Execution procedure
1. Read SEC and target/runtime/source docs; identify trust boundaries (source, package, bootstrap binary, runtime, FFI, browser imports, storage and deployment). No exploit development or credential access.
2. Record known limitations and dependency provenance, verify release checksum strategy, distinguish type/effect checking from sandbox and authorization. Avoid unaudited crypto/TLS in production.
3. Specify safe synthetic negative checks for denied effects, invalid inputs, controlled error paths and stale/corrupt artifacts. Execution needs separate authority, bounded environment and no live private data.
4. Report risk, impact, mitigation, residual uncertainty and stop condition; if upstream vulnerability discovered, keep private and obtain operator authorization for any disclosure.

## Expected outputs
Scoped risk register, evidence map, mitigations, accepted/unaccepted boundaries and review disposition.

## Failure conditions
Untrusted packages, unsafe native access, secrets, unresolved security issue, unknown license or unsupported host triggers hold; do not bypass.

## Acceptance gates
No claim of secure production readiness; provenance and controls demonstrated where claimed; private reporting only.

## Evidence and boundaries
Record in the [receipt schema](../../receipts/receipt-schema.json), reference [upstream evidence](../../research/sources.json), follow [acceptance](../../verification/ACCEPTANCE.md). Genesis activity is research and documentation only; commands for future work are specifications, not performed tests.
