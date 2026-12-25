---
name: intermediate-representation-analysis
description: Inspect source lowering and distinguish AST, CFG, BIR and LLVM representations.
---

# IntermediateRepresentationAnalysis

Status: **documented procedure; not executed, installed, independently qualified or operator-accepted**. Version 0.0.1. The governing authority and scope are AGENTS.md; do not infer new permissions from this skill.

## Activation conditions
When a diagnostic, optimization, code generation or behavioral difference requires IR evidence.

## Required inputs
Pinned compiler and target; minimal synthetic fixture; independent expected semantics; exact build mode and output strategy.

## Execution procedure
1. Review CFG/BIR/IR/PROVE and LLVM-IR source owners, codegen/target profile, and relevant release docs; trace which representation the actual tool exposes.
2. Specify expected control flow, operations, types, side effects and data dependencies; avoid requiring identical instructions for semantic equivalence.
3. Only after execution approval, emit supported IR under pinned flags and preserve complete artifacts/hash; compare normalized text only after retaining originals; validate SSA/verification and associated actual binary output.
4. Classify divergence as expected representation change, invalid IR, suspicious lowering, target ABI mismatch or wrong behavior; reduce fixture and refer to differential testing.

## Expected outputs
Source-to-IR stage/flag mapping, IR artifact identities, diff, semantic checks and unresolved findings.

## Failure conditions
Unavailable introspection, unproved representation equivalence, failed verifier, missing artifact or inconsistent target yields pending/failure.

## Acceptance gates
No conflation of BIR and LLVM IR; linking to actual source and artifact; behavioral result tested separately.

## Evidence and boundaries
Record in the [receipt schema](../../receipts/receipt-schema.json), reference [upstream evidence](../../research/sources.json), follow [acceptance](../../verification/ACCEPTANCE.md). Genesis activity is research and documentation only; commands for future work are specifications, not performed tests.
