---
name: upstream-version-intelligence
description: Reconcile a pinned release against new changes and known defects without auto-updating.
---

# UpstreamVersionIntelligence

Status: **documented procedure; not executed, installed, independently qualified or operator-accepted**. Version 0.0.1. The governing authority and scope are AGENTS.md; do not infer new permissions from this skill.

## Activation conditions
When considering a new release, change to baseline or newly discovered upstream issue.

## Required inputs
Current full SHA/tag/tree; proposed ref; release notes, security policy, seed and known regressions.

## Execution procedure
1. Resolve exact tag to commit and release publication identity; compare with current baseline.
2. Read breaking changes, fixes, migration notes, target/dependency versions, source-owner and affected diagnostics; capture upstream-reported tests separately.
3. Record cache-format/migration and toolchain dispatch changes; compare current seed versus selected compiler; enumerate existing fixtures that must rerun.
4. Prepare a proposed adoption or hold decision with compatibility, licensing, known risks and rollback. Do not change pins or install without authority.

## Expected outputs
Version delta, changed capability matrix, old/new SHA and links, proposed action and verification agenda.

## Failure conditions
Unknown tag identity, unstable compatibility, missing release checksum or security blocker holds adoption.

## Acceptance gates
Version facts source-linked, actual changes separated from future plans, no automatic upgrade, prior accepted baseline intact.

## Evidence and boundaries
Record in the [receipt schema](../../receipts/receipt-schema.json), reference [upstream evidence](../../research/sources.json), follow [acceptance](../../verification/ACCEPTANCE.md). Genesis activity is research and documentation only; commands for future work are specifications, not performed tests.
