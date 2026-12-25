---
name: compiler-diagnostic-analysis
description: Classify compiler diagnostics, runtime traps, and build/host failures without guessing.
---

# CompilerDiagnosticAnalysis

Status: **documented procedure; not executed, installed, independently qualified or operator-accepted**. Version 0.0.1. The governing authority and scope are AGENTS.md; do not infer new permissions from this skill.

## Activation conditions
When a build/check or authorized execution reports an error or unexpected success.

## Required inputs
Exact command, working scope, version, target, mode, source span, full stderr/stdout and exit code, expected outcome.

## Execution procedure
1. Preserve original diagnostic and minimal relevant source; redact credentials only in publication copy.
2. Identify phase (lex/parse/resolve/type/effect/ownership/BIR/emit/link/runtime/host) from observed result, map to source owner and tests, label uncertain.
3. Reduce fixture without changing semantic failure; compare valid control and invalid case. Distinguish diagnostic wording changes from correctness.
4. If separately authorized reproduce fresh on exact toolchain, record expected vs actual; do not add bypass flags or suppress valid checks. Capture proposed correction and regression.

## Expected outputs
Triage record, signature, smallest repro, expected/actual, source owner, suggested next test.

## Failure conditions
No original diagnostic, ambiguous phase, version mismatch, or failure disappears unreproduced: report unresolved, do not invent root cause.

## Acceptance gates
Exact diagnostic/exit status retained; classification evidence traced; valid/invalid controls; no unsupported fix or bypass.

## Evidence and boundaries
Record in the [receipt schema](../../receipts/receipt-schema.json), reference [upstream evidence](../../research/sources.json), follow [acceptance](../../verification/ACCEPTANCE.md). Genesis activity is research and documentation only; commands for future work are specifications, not performed tests.
