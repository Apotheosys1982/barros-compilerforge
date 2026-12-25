# BARROS CompilerForge

[![Genesis v0.0.1](https://img.shields.io/badge/Genesis-v0.0.1-15564e)](CHANGELOG.md)
[![Status Research](https://img.shields.io/badge/Status-Research%20only-8a5f2a)](ROADMAP.md)
[![Blood v0.0.23](https://img.shields.io/badge/Blood-v0.0.23-b32035)](https://github.com/anomalyco/blood/releases/tag/v0.0.23)
[![Skills 15 specified](https://img.shields.io/badge/Agent%20skills-15%20specified-15564e)](skills/README.md)
[![Qualification Pending](https://img.shields.io/badge/Compiler%20qualification-Pending-6b7280)](verification/ACCEPTANCE.md)

**Genesis v0.0.1 | December 25, 2026 | Research and documentation**

An independent BARROS research environment for AI-assisted compiler engineering, language tooling, portable computation and reproducible executable verification. Blood is the inaugural upstream language under study. CompilerForge is not Blood, an official Anomaly project, a replacement compiler, a fork, an installed toolchain or a released compiler implementation.

## Why this exists

Source language, compiler, runtime and machine instructions are distinct layers. CompilerForge studies the relationships between them, evaluates output correctness and resource costs, preserves test evidence, and builds transferable engineering knowledge for human-directed coding agents. Architecture and qualification should survive a change of agent, language or hardware.

## Start here (human or agent)

1. Read [AGENTS.md](AGENTS.md) for task authority and operating boundaries.
2. Read [UPSTREAM.md](UPSTREAM.md) and [the pinned source map](research/BLOOD-SUBSYSTEM-MAP.md). Verify the exact reference, not a moving branch.
3. Select a [skill](skills/README.md) using [skills/registry.json](skills/registry.json). All fifteen are written procedures, not executed or installed skills.
4. Select the relevant [contract](specifications/COMPUTATIONAL-CONTRACT.md) and [pre-registered experiment](experiments/README.md).
5. Apply [acceptance gates](verification/ACCEPTANCE.md), preserve a [receipt](receipts/README.md) and record failures in [interventions](interventions/README.md).
6. Use [recovery](recovery/RECOVERY.md) and [BLACKBOX.json](BLACKBOX.json) to verify where the project stands. No execution without a separate operator-approved work order.

## Repository architecture

| Path | Canonical responsibility |
|---|---|
| [docs/](docs/ARCHITECTURE.md) | Architecture, authority and cross-project boundaries |
| [research/](research/README.md) | Version-pinned source intelligence and explicitly unresolved questions |
| [skills/](skills/README.md) | Fifteen discoverable procedural specifications |
| [specifications/](specifications/COMPUTATIONAL-CONTRACT.md) | Language-neutral, testable computational and evidence contracts |
| [experiments/](experiments/README.md) | Pre-registered hypotheses, synthetic fixtures and measurement plans |
| [verification/](verification/ACCEPTANCE.md) | Acceptance protocol and publication-only qualification |
| [receipts/](receipts/README.md) | Persistent receipts distinguishing research, execution and acceptance |
| [interventions/](interventions/README.md) | Failure intelligence and regression lineage |
| [recovery/](recovery/RECOVERY.md) | Independent reconstruction and next-agent intake |

## Current evidence

Pinned upstream: [Blood v0.0.23](https://github.com/anomalyco/blood/releases/tag/v0.0.23), commit [f3fc22c](https://github.com/anomalyco/blood/commit/f3fc22cb0beab5bef698feaf274a7d472deb61af). Public source and release documentation inspected. No Blood installation, execution, benchmark, native or browser build, upstream contribution or independent operator acceptance is claimed. Research is a bounded source survey, not a complete compiler audit. See [roadmap](ROADMAP.md) and [competency evidence](docs/COMPETENCY-EVIDENCE.md).

## Attribution

Blood is developed by Anomaly (OpenCode team), distributed upstream under its MIT license. CompilerForge is independent research, with no affiliation or endorsement. [Upstream and IP boundaries](UPSTREAM.md). This repository has no license grant at Genesis; public inspection does not itself grant reuse rights. Upstream code is not redistributed.

**Strategic authority:** John P. Barros III. **Publication execution:** TERMINUS. **Independent acceptance:** pending separate review. Subsequent compiler implementation requires a new operator decision.
