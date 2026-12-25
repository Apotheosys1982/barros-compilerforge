---
name: webassembly-qualification
description: Qualify a prebuilt Wasm module in a target browser without conflating local execution and compilation.
---

# WebAssemblyQualification

Status: **documented procedure; not executed, installed, independently qualified or operator-accepted**. Version 0.0.1. The governing authority and scope are AGENTS.md; do not infer new permissions from this skill.

## Activation conditions
When separately authorized to build, execute or integrate a browser-targeted kernel.

## Required inputs
Pinned target profile and linker; source, artifact digest, schema/ABI, expected output, browser/device identity, allowed host imports, stable origin and offline policy.

## Execution procedure
1. Distinguish freestanding wasm32-unknown-unknown, WASI and native bootstraps; review TARGETS and SYS. Inspect required Wasm-capable linker/compiler and explicit imports; do not assume a browser shell.
2. After approved host build, record Wasm module bytes/digest, export/import list, memory/ABI, fixture and test harness; reject undeclared host services.
3. Run prebuilt module on actual supported browser and compare oracle; separate fetch/instantiate, allocation/copy and warm compute. Test failure and input variation; if offline claimed, pre-cache pinned assets once then reopen without network or remote fallback.
4. Qualify physical iPhone separately from emulated WebKit, and source compilation inside the browser separately from prebuilt execution. Record storage/recovery and untouched prior product origin.

## Expected outputs
Build target/host evidence, module imports/exports, semantic outputs, browser/device logs and separately labeled offline/compilation statuses.

## Failure conditions
Unknown imports, host fallback, mobile untested, target mismatch, artifact hash change or failed fixture; no browser claim from native build alone.

## Acceptance gates
Exact artifact run in actual claimed browser; oracle parity, authorized effects, no hidden network; physical/compile-inside-browser claims require their own proof.

## Evidence and boundaries
Record in the [receipt schema](../../receipts/receipt-schema.json), reference [upstream evidence](../../research/sources.json), follow [acceptance](../../verification/ACCEPTANCE.md). Genesis activity is research and documentation only; commands for future work are specifications, not performed tests.
