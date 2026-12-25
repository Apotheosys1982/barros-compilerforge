---
name: compiler-optimization-qualification
description: Determine if a proposed optimization preserves semantics and improves a real bottleneck.
---

# CompilerOptimizationQualification

Status: **documented procedure; not executed, installed, independently qualified or operator-accepted**. Version 0.0.1. The governing authority and scope are AGENTS.md; do not infer new permissions from this skill.

## Activation conditions
When proposing a compiler rewrite/pass or evaluating performance of an approved candidate.

## Required inputs
Baseline artifact, pass owner, pre-registered semantic properties, independent oracle and metrics, input corpus, target, flags, resource budget.

## Execution procedure
1. Read OPT, PROVE, LLVM-IR, release intelligence and historical pair loop failure. Identify transformation preconditions, semantics and canonical owner; no new pass at Genesis.
2. Specify positive/negative control around preconditions: aliasing, bounds, overflow, side effects, repeated state, nested loops, invalid inputs. Compare baseline/candidate source-to-executable outputs across modes.
3. After explicit approval inspect IR/binary output and run full differential gate; preserve solver limits and actual counterexamples; do not assume IR witness covers host workflow.
4. Then run pre-registered same-workload timing: cold/warm, medians, sample count, dispersion, memory, transfer/instantiate, code size; compare overall and kernel separately. Hold on unmeasurable benefit.

## Expected outputs
Before/after proof scope, pass evidence, exact artifacts, comparator timings, limits and adoption recommendation.

## Failure conditions
Incorrect output, unsupported proof, benchmark mismatch, hidden costs, stale state, missing approval or no repeatable useful benefit.

## Acceptance gates
Semantic parity and full relevant regressions first; measured benefit under matched conditions; explicitly reject universal superiority.

## Evidence and boundaries
Record in the [receipt schema](../../receipts/receipt-schema.json), reference [upstream evidence](../../research/sources.json), follow [acceptance](../../verification/ACCEPTANCE.md). Genesis activity is research and documentation only; commands for future work are specifications, not performed tests.
