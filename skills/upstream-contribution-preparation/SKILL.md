---
name: upstream-contribution-preparation
description: Prepare a reproducible upstream issue or proposed patch package without transmitting it.
---

# UpstreamContributionPreparation

Status: **documented procedure; not executed, installed, independently qualified or operator-accepted**. Version 0.0.1. The governing authority and scope are AGENTS.md; do not infer new permissions from this skill.

## Activation conditions
When a precise upstream defect, documentation gap or proposed improvement is identified.

## Required inputs
Pinned issue/version, license, tested minimal synthetic reproduction where available, upstream guidelines, operator authorization and security classification.

## Execution procedure
1. Verify existing issue/PR and source owner, avoid duplication. Distinguish upstream-reported defects from own observation and identify affected version/commit.
2. Prepare concise reproduction with expected vs actual, version, target, flags, minimal source, logs and independently checked evidence; no case data, tokens or unsupported results.
3. If a patch is separately authorized, isolate work, preserve license notices, use upstream canonical stage owner and run relevant tests; do not claim acceptance until actual upstream result.
4. Draft contribution and review privately, classify security findings for private advisory process; no posting, fork or external transmission without explicit separate approval.

## Expected outputs
Proposed issue/patch packet, evidence, test scope, attribution, unresolved caveats and transmission status.

## Failure conditions
Duplicate unresolved, not reproduced, upstream changed, security-sensitive or authority missing: hold; do not present research as a contribution.

## Acceptance gates
Accurate status, exact reproducer and scope, licensing and explicit review/transmission authorization; no new issue/PR at Genesis.

## Evidence and boundaries
Record in the [receipt schema](../../receipts/receipt-schema.json), reference [upstream evidence](../../research/sources.json), follow [acceptance](../../verification/ACCEPTANCE.md). Genesis activity is research and documentation only; commands for future work are specifications, not performed tests.
