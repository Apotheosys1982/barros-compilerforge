---
name: arm64-qualification
description: Establish native execution qualification on Apple Silicon without assuming cross-compilation or emulation is physical proof.
---

# ARM64Qualification

Status: **documented procedure; not executed, installed, independently qualified or operator-accepted**. Version 0.0.1. The governing authority and scope are AGENTS.md; do not infer new permissions from this skill.

## Activation conditions
When operator authorizes actual native build or test on Apple Silicon.

## Required inputs
Pinned Blood release and seed, actual host OS/architecture, SDK/Clang/linker, 8GB budget, source+oracle, artifact and target profile.

## Execution procedure
1. Check upstream macOS ARM64 target, prerequisites and actual device; distinguish simulator, iOS staticlib and executable. Confirm approved environment and no direct remote device access beyond scope.
2. After approval use verified isolated toolchain and clean cache root; record exact flags, target triple, active compiler, binary hash and format/ISA inspection.
3. Execute candidate/controls on the physical claimed target; compare exact outputs and typed failures across modes; collect memory/CPU/time and filesystem footprint with limits.
4. Separate cold/warm; retain build/runtime logs, dependencies and clean-host limitation. Do not promote from cross-build or QEMU/emulator only.

## Expected outputs
Target/host receipt, artifact identity, native actual output, resource/failure report and independent reproducibility boundary.

## Failure conditions
No physical device access, missing SDK, OOM, linker or wrong-code failure, emulator-only or unsupported platform: pending/not qualified.

## Acceptance gates
Actual ARM64 execution and oracle parity on named target; resource within budget; no iOS/browser or full compiler portability inference.

## Evidence and boundaries
Record in the [receipt schema](../../receipts/receipt-schema.json), reference [upstream evidence](../../research/sources.json), follow [acceptance](../../verification/ACCEPTANCE.md). Genesis activity is research and documentation only; commands for future work are specifications, not performed tests.
