---
name: compiler-regression-capture
description: Translate compiler failures into durable, source-bound regression knowledge.
---

# CompilerRegressionCapture

Status: **documented procedure; not executed, installed, independently qualified or operator-accepted**. Version 0.0.1. The governing authority and scope are AGENTS.md; do not infer new permissions from this skill.

## Activation conditions
When a reported or freshly observed compiler defect needs a reproducible record or corrective test.

## Required inputs
Original failure/artifact/log; exact ref/mode/target, independent oracle, permission, prior intervention ID if related.

## Execution procedure
1. Classify source as upstream-reported vs locally reproduced; never upgrade reported failure to fresh actual reproduction.
2. Capture smallest original synthetic input reproducing failure and expected valid/invalid output; preserve original before reducing; include no sensitive data.
3. After approval verify negative control fails on affected candidate and positive control passes on corrected candidate with same fixture. Preserve seed/replay, structured outputs and exact mode.
4. Link failure, proposed fix, verification and EIL applicability; retain unsolved status. No silent replacement of historical results.

## Expected outputs
Intervention ID, fixture/repro, source links, negative/positive evidence, correction scope, regression and remaining limits.

## Failure conditions
No reproduction, uncertain source, corrected path not tested, or unavailable version: record explicitly rather than manufacturing negative evidence.

## Acceptance gates
Historical and local evidence separate; independent expected output; actual fresh negative/positive where authorized; traceable immutable record.

## Evidence and boundaries
Record in the [receipt schema](../../receipts/receipt-schema.json), reference [upstream evidence](../../research/sources.json), follow [acceptance](../../verification/ACCEPTANCE.md). Genesis activity is research and documentation only; commands for future work are specifications, not performed tests.
