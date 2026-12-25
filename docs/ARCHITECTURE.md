# CompilerForge architecture | Genesis

Documented research environment, not software implementation.

```mermaid
flowchart LR
  O[Operator: intent and authority] --> C[Contract and acceptance criteria]
  C --> S[Skills and pinned upstream research]
  S --> A[Authorized executing agent]
  A --> Q[Isolated candidate & independent oracle]
  Q --> V[Compiler and behavior verification]
  V --> R[BLACKBOX receipt / intervention]
  R --> I[Independent acceptance review]
  I --> O
```

Source language defines syntax and semantics. Its frontend parses and checks; intermediate forms encode computational meaning and proofs; backends generate target instructions; runtimes/host adapters mediate effects; linking packages executable artifacts. A common ISA or Wasm target does not imply same binary or behavior. Exact algorithms, data layout, compiler optimizations, runtime and host boundaries determine results. Decompiled pseudocode is not original source.

## Canonical authorities

AGENTS.md is the process contract. UPSTREAM.md and research/sources.json are pinned evidence; specifications/ owns semantic contracts, experiments/ owns planned measurements, verification/ owns gates, receipts/ records actual outcomes and interventions/ records failures. ROADMAP.md is proposed sequencing, not authority. Conflict: stop, preserve both, seek current operator clarification.

## Intended kernel architecture (proposed)

UI or terminal -> coordinator selects approved procedure -> pure typed kernel -> outcome/error -> host-mediated authorized effect. Use a language-neutral schema; retain independent oracle and adapter parity. Keep compute and model inference separate; runtime services are explicit, never inferred from AI output. No sandbox escape, dependency shadowing, live transactions or remote fallback. Local and shared workspace identity/revision/digest are distinct.

## Acceptance classes

Research: inspected upstream sources. Specification: a designed but unexecuted procedure. Document verification: structural/content checks on public files. Implementation: actual source and build under an approved work order. Behavioral qualification: fresh runnable result with exact test scope. Independent review: separate reviewer, no self-attested acceptance. Operator accepted: explicit acceptance of specific revision and target. These states are not interchangeable.

Read [integration boundaries](INTEGRATION-BOUNDARIES.md), [governance](GOVERNANCE.md) and [competency evidence](COMPETENCY-EVIDENCE.md).
