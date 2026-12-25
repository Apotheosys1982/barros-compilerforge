---
name: differential-compiler-testing
description: Design exact semantic comparison among equivalent implementations and modes.
---

# DifferentialCompilerTesting

Status: **documented procedure; not executed, installed, independently qualified or operator-accepted**. Version 0.0.1. The governing authority and scope are AGENTS.md; do not infer new permissions from this skill.

## Activation conditions
When testing a candidate kernel, compiler pass or toolchain correctness.

## Required inputs
Frozen input/expected fixture, independent reference implementation or hand-calculated oracle, identical contract/types, pinned compiler flags, permitted synthetic effects.

## Execution procedure
1. Read contract and acceptance criteria; freeze fixture and independently determined expected outputs, including invalid cases and repeated execution.
2. Define integer widths, overflow, endianness, float tolerance if needed, error precedence and state transitions; reject undefined behavior or mismatched semantics.
3. After separate execution authorization, compare reference, candidate dev/release and other target outputs, not just each other. Include actual executable runs and no cached result substitution.
4. On discrepancy preserve counterexample, logs and generated source/IR; shrink without losing failure, classify with diagnostic and regression skills. Do not benchmark until parity.

## Expected outputs
Comparison matrix per input/mode/target, exact expected/actual, fail counts, hashes, minimized reproduction.

## Failure conditions
Self-oracle, missing result, invalid input treated as success, mismatched algorithms, lost failure, changed fixture or output disagreement blocks.

## Acceptance gates
100% contract fixture agreement before timing; report untested cases separately; independent oracle + fresh runs.

## Evidence and boundaries
Record in the [receipt schema](../../receipts/receipt-schema.json), reference [upstream evidence](../../research/sources.json), follow [acceptance](../../verification/ACCEPTANCE.md). Genesis activity is research and documentation only; commands for future work are specifications, not performed tests.
