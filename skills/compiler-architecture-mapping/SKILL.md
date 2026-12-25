---
name: compiler-architecture-mapping
description: Map compiler stages and dependency boundaries without treating directory names as a full call graph.
---

# CompilerArchitectureMapping

Status: **documented procedure; not executed, installed, independently qualified or operator-accepted**. Version 0.0.1. The governing authority and scope are AGENTS.md; do not infer new permissions from this skill.

## Activation conditions
When investigating a compiler subsystem, owner, pipeline boundary or cross-stage defect.

## Required inputs
Pinned source tree; target feature and failing stage; existing map; relevant tests; scope of source read.

## Execution procedure
1. Consult source map and compiler README; locate canonical owner in upstream docs/invariants.md.
2. Inspect actual definitions and caller references for the selected stage; distinguish documented flow, direct observation and inferred edge.
3. Trace inputs/outputs and error states through adjacent stages, including cache keys and target selection where applicable.
4. Record source/path/blob and edge evidence in a graph or table; list missing call sites and conflicting ownership, avoid adding duplicate passes.

## Expected outputs
Versioned subsystem/edge map, stage contract, source provenance and unresolved edges.

## Failure conditions
Path missing, source too large, branch changed or docs conflict: don't assert unsupported edges or alter code.

## Acceptance gates
Every node has verified upstream path; edges labeled source-observed or inferred; status distinction and version preserved.

## Evidence and boundaries
Record in the [receipt schema](../../receipts/receipt-schema.json), reference [upstream evidence](../../research/sources.json), follow [acceptance](../../verification/ACCEPTANCE.md). Genesis activity is research and documentation only; commands for future work are specifications, not performed tests.
