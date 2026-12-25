# Language semantics | bounded source review

At v0.0.23, Blood's language guide uses dotted namespaces, qualified names and explicit pub/priv markers. Types include scalar values, structured and variant types, arrays/slices and constrained references (LANG, AST). The guide distinguishes planned visibility semantics from current behavior; pin before using new syntax.

Service requirements are declared through needs; provider composition through provide; error rows via fails. A fixed clock or memory provider can isolate effects in a test (EFFECT-DOC, EFFECT, PROVIDE, SYS). A service contract is not permission to use a host system or share a private workspace. An effect can be selected at compilation yet still have runtime dependencies.

Ownership analyses track loans and liveness, with runtime support for allocations (OWN-FLOW, OWN-LIVE, RT). The upstream policy explicitly acknowledges checker gaps; no universal memory-safety statement is justified. Distinguish static rejection, runtime trap, typed failure and host denial. Keep actual diagnostics and mode.

The compiler's typed/control-flow/BIR representations and LLVM IR are separate. Upstream documents BIR interpretation for compile-time derive/const code; release v0.0.23 notes removal of a native LLVM comptime worker. No assumption that a source language's verifier can prove arbitrary external application rules.

User-facing verify includes model and randomized testing, with a bounded verdict distinct from proof (VERIFY). A useful test must define actual reachable states, properties, an independent oracle, negative fixtures and limits; a no-op invariant is inadequate.

All IDs resolve through [sources.json](sources.json). No syntax example has been compiled by CompilerForge. Further work: independently verify accepted/rejected examples only after approval.
