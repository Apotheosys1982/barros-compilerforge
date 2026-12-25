---
name: engineering-provenance
description: Maintain source-to-artifact attribution and evidence identity through agent changes.
---

# EngineeringProvenance

Status: **documented procedure; not executed, installed, independently qualified or operator-accepted**. Version 0.0.1. The governing authority and scope are AGENTS.md; do not infer new permissions from this skill.

## Activation conditions
When publishing research, preparing a build, or presenting a qualification claim.

## Required inputs
Owner/source refs, exact local head, upstream full commit and license, artifact/input/path list, authority and public boundary.

## Execution procedure
1. Record original source and exact versions; classify each file and each datum as public, synthetic or private. Do not publish private contents/credentials.
2. Capture artifact digests via established SHA-256 tools, commit/blob IDs, exact commands, host/runtime and output identity; document omissions and normalization while retaining originals.
3. After authorized publication read back actual branch/tree and bytes, compare expected inventory; receipt records target commit externally or in a subsequent record, not self-referential hash.
4. Classify evidence and rights; update competence/recovery references, keep superseded receipts; no backdating.

## Expected outputs
Inventory with exact identities, source mapping, artifact hashes/readback, authority classification, evidence limitations.

## Failure conditions
Unverified source, mismatched digest, inconsistent version/authority, private disclosure or missing license notice stops.

## Acceptance gates
Independent retrieval and equality when claimed; no unsupported self-referential digest or test/status inflation.

## Evidence and boundaries
Record in the [receipt schema](../../receipts/receipt-schema.json), reference [upstream evidence](../../research/sources.json), follow [acceptance](../../verification/ACCEPTANCE.md). Genesis activity is research and documentation only; commands for future work are specifications, not performed tests.
