---
name: compiler-bootstrap-qualification
description: Specify and later qualify a reproducible self-hosting compiler build chain.
---

# CompilerBootstrapQualification

Status: **documented procedure; not executed, installed, independently qualified or operator-accepted**. Version 0.0.1. The governing authority and scope are AGENTS.md; do not infer new permissions from this skill.

## Activation conditions
When operator explicitly authorizes isolated compiler provisioning/bootstrap; before accepting self-hosting or portable recovery.

## Required inputs
Exact upstream commit/tag, seed manifest/checksum, target OS/ISA, dependency/SDK/linker versions, fresh writable cache/storage, resource budget and authority.

## Execution procedure
1. Read pinned seed.json, BOOT, TOOLS, WORKFLOW and TARGETS plus actual bootstrap script before running. Verify release asset digest against independently retrieved upstream published checksum; record expected asset and platform.
2. Plan separate seed, stage1 and stage2 output folders; record active compiler binary path/hash and selected toolchain. Use new temporary cache root, no implicit external package fetch or global install.
3. After approval run upstream documented stage gates and fresh-app known-answer test with exact commands, outputs, exit codes, peak RAM/storage and stage hashes; stop on resource excess, fallback or digest mismatch.
4. Examine stage identity; repeated independently built outputs may differ for justified metadata, so compare exact bytes or explicitly describe and verify normalized/semantic equivalence. Retain failed stage, rollback and clean-host gap.

## Expected outputs
Seed release identity, stage/build receipts, artifact hashes, fresh test output, dependency graph, resource measurements and recovery steps.

## Failure conditions
Missing approval, unchecked installer, unsupported host, wrong active compiler, implicit seed update, resource limit, stale cache or test failure blocks.

## Acceptance gates
All claimed stages actually built; new compiler ran independent fresh app; no hidden fallback; clean cache/host claims matched to actual context. No Genesis build.

## Evidence and boundaries
Record in the [receipt schema](../../receipts/receipt-schema.json), reference [upstream evidence](../../research/sources.json), follow [acceptance](../../verification/ACCEPTANCE.md). Genesis activity is research and documentation only; commands for future work are specifications, not performed tests.
