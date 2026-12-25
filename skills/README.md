# CompilerForge skills

Fifteen discoverable, individually scoped SKILL.md specifications. A repository skill is not a registered or installed executing capability in any agent. A compatible agent locates the file via [registry.json](registry.json) and applies it only within current authorization. Installation, retrieval, execution and reuse would each need proof.

| Skill | Responsibility |
|---|---|
| [BloodLanguageReconnaissance](blood-language-reconnaissance/SKILL.md) | Locate syntax and semantic requirements for a precisely stated language question. |
| [CompilerArchitectureMapping](compiler-architecture-mapping/SKILL.md) | Map compiler stages and dependency boundaries without treating directory names as a full call graph. |
| [UpstreamVersionIntelligence](upstream-version-intelligence/SKILL.md) | Reconcile a pinned release against new changes and known defects without auto-updating. |
| [CompilerBootstrapQualification](compiler-bootstrap-qualification/SKILL.md) | Specify and later qualify a reproducible self-hosting compiler build chain. |
| [IntermediateRepresentationAnalysis](intermediate-representation-analysis/SKILL.md) | Inspect source lowering and distinguish AST, CFG, BIR and LLVM representations. |
| [CompilerDiagnosticAnalysis](compiler-diagnostic-analysis/SKILL.md) | Classify compiler diagnostics, runtime traps, and build/host failures without guessing. |
| [DifferentialCompilerTesting](differential-compiler-testing/SKILL.md) | Design exact semantic comparison among equivalent implementations and modes. |
| [CompilerOptimizationQualification](compiler-optimization-qualification/SKILL.md) | Determine if a proposed optimization preserves semantics and improves a real bottleneck. |
| [WebAssemblyQualification](webassembly-qualification/SKILL.md) | Qualify a prebuilt Wasm module in a target browser without conflating local execution and compilation. |
| [ARM64Qualification](arm64-qualification/SKILL.md) | Establish native execution qualification on Apple Silicon without assuming cross-compilation or emulation is physical proof. |
| [CompilerRegressionCapture](compiler-regression-capture/SKILL.md) | Translate compiler failures into durable, source-bound regression knowledge. |
| [EngineeringProvenance](engineering-provenance/SKILL.md) | Maintain source-to-artifact attribution and evidence identity through agent changes. |
| [IndependentAgentRecovery](independent-agent-recovery/SKILL.md) | Recover context and later artifacts without inherited conversation assumptions. |
| [CompilerSecurityReview](compiler-security-review/SKILL.md) | Evaluate security boundaries and supply-chain risks for a specific proposed compiler task. |
| [UpstreamContributionPreparation](upstream-contribution-preparation/SKILL.md) | Prepare a reproducible upstream issue or proposed patch package without transmitting it. |

## Example handoff (research only)
> Read AGENTS.md and the source map. Activate CompilerArchitectureMapping and BloodLanguageReconnaissance for the relevant pinned Blood subsystem. Report verified source paths and unresolved edges. Do not execute tools, install or modify source beyond the current work order.

For any later authorized experimentation, pair appropriate skills with a registered contract, fixture and acceptance gate. Preserve failure information; an independently recovered description is not behavioral proof.
