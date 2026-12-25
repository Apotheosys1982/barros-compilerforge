---
name: blood-language-reconnaissance
description: Locate syntax and semantic requirements for a precisely stated language question.
---

# BloodLanguageReconnaissance

Status: **documented procedure; not executed, installed, independently qualified or operator-accepted**. Version 0.0.1. The governing authority and scope are AGENTS.md; do not infer new permissions from this skill.

## Activation conditions
When a syntax, type, ownership, effect or error claim must be established against a specific Blood revision.

## Required inputs
Exact tag+commit; minimal language question; target/mode; AGENTS.md; research source map; suspected example, if any.

## Execution procedure
1. Read the pinned guide and source map LANG, AST, LEX, PARSE, CHECK and EFFECT-DOC as applicable; distinguish planned syntax from current semantics.
2. Trace the relevant construct through lexer/parser, resolver and type/effect owner. Record definitions, path/line range, blob SHA, and unresolved interpretation.
3. Write a tiny original positive and negative example as a fixture specification; specify expected diagnostics or behavior, not guessed error text.
4. When separate execution is authorized only, run compiler example on recorded mode/version and compare against expected outcomes. Keep exact output and failure provenance.

## Expected outputs
Versioned findings, source links, fixture intent, expected outcome, ambiguity and receipt.

## Failure conditions
Unpinned source, conflicting docs/source, unsupported form or unverified diagnostic must stay unresolved. No execution at Genesis.

## Acceptance gates
Every claim has versioned source; expected vs observed labels; no made-up syntax/diagnostics; if run authorized, separate source acceptance from behavioral result.

## Evidence and boundaries
Record in the [receipt schema](../../receipts/receipt-schema.json), reference [upstream evidence](../../research/sources.json), follow [acceptance](../../verification/ACCEPTANCE.md). Genesis activity is research and documentation only; commands for future work are specifications, not performed tests.
