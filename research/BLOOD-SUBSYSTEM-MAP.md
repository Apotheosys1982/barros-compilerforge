# Blood subsystem map | v0.0.23

All paths resolve at [f3fc22cb0beab5bef698feaf274a7d472deb61af](https://github.com/anomalyco/blood/commit/f3fc22cb0beab5bef698feaf274a7d472deb61af). See [machine-readable evidence](sources.json) for exact blob SHAs and inspected excerpt scopes. Findings are source observations or upstream descriptions, not a reconstructed call graph or executed proof.

```mermaid
flowchart LR
  L[Lexer / parser] --> AST[AST / ingest / resolve]
  AST --> T[Type / effects / elaboration]
  T --> CFG[Checked CFG / ownership]
  CFG --> BIR[BIR verification and lowering]
  BIR --> DEV[Direct dev backend]
  BIR --> LLVM[LLVM emission / linker]
  DEV --> N[Native image]
  LLVM --> TARGET[Target artifact: native or Wasm]
  Q[Tracked query / store] -.-> AST
  Q -.-> T
  Q -.-> BIR
```

This is a conceptual dependency map derived from upstream compiler README, source headers and directories. Feedback loops, code paths and actual pass scheduling vary: verify imports/callers before editing.

| Evidence | Source owner | Finding |
|---|---|---|
| LEX | [compiler/syntax/parse/lex.blood](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/compiler/syntax/parse/lex.blood) | Token classification, lexical numeric/sign context and token scanning; inspect complete lexer before changing grammar. |
| PARSE | [compiler/syntax/parse.blood](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/compiler/syntax/parse.blood) | Token records carry spelling, span and newline; cursor and nesting limit enforce parsing boundaries. |
| AST | [compiler/syntax/ast.blood](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/compiler/syntax/ast.blood) | Canonical AST type variants have ordered wire representation; variant/field reordering can alter stored definition hashes. |
| SYN-DOC | [compiler/syntax/README.md](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/compiler/syntax/README.md) | Documents lexer, token tables, recursive-descent parser and AST canonicalization. |
| RESOLVE | [compiler/resolve/resolve.blood](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/compiler/resolve/resolve.blood) | Name resolution settles references and binder levels; type decisions are deferred to check. |
| CHECK | [compiler/check/stage.blood](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/compiler/check/stage.blood) | Stage uses expected types and refinement checks on field defaults; rejection is explicit where proof is unavailable. |
| EFFECT | [compiler/check/service.blood](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/compiler/check/service.blood) | Service provider selection uses typed paths and the innermost matching provider; static service evidence. |
| PROVIDE | [compiler/check/provide.blood](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/compiler/check/provide.blood) | Provider reachability and restrictions for nested/scoped/parallel bodies; not an OS sandbox. |
| OWN-FLOW | [compiler/own/flow.blood](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/compiler/own/flow.blood) | Loan provenance, root/path, vacancy and holder metadata. |
| OWN-LIVE | [compiler/own/live.blood](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/compiler/own/live.blood) | Liveness records entry/exit sets and loan endpoints; drop information represented explicitly. |
| LOWER | [compiler/cfg/lower_bir.blood](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/compiler/cfg/lower_bir.blood) | Checked graph lowered toward BIR; describes transformation before ownership planning completes. |
| BIR | [compiler/bir/bir.blood](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/compiler/bir/bir.blood) | BIR wire envelope and frame handling, including version identity; this is not LLVM IR. |
| IR | [compiler/ir/ty.blood](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/compiler/ir/ty.blood) | Internal type representation; read complete definitions before relying on a specific kind. |
| PROVE | [compiler/prove/README.md](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/compiler/prove/README.md) | BIR certificate verification, structural/SSA/type checks, numeric facts and ownership verification; not general proof assistant. |
| OPT | [compiler/emit/quick_opt.blood](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/compiler/emit/quick_opt.blood) | Direct-dev fast BIR transformations include conservative scalar replacement, match threading and byte-load merging; witness validation/fallback documented. |
| LLVM-IR | [compiler/emit/emit_ir.blood](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/compiler/emit/emit_ir.blood) | Text LLVM module output and linking bootstrap manifest; use CLI documented for pinned release. |
| NATIVE | [compiler/emit/native/compile.blood](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/compiler/emit/native/compile.blood) | Clang compiler arguments and native object/receipt helpers; distinguish native C package compilation from all code generation. |
| TARGET | [compiler/codegen/target_profile.blood](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/compiler/codegen/target_profile.blood) | Target profiles include architecture, OS, ABI and SDK choices; Apple variants are not all runnable on Mac. |
| ARM64 | [compiler/dev_arm64/emit.blood](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/compiler/dev_arm64/emit.blood) | Development ARM64 image uses relocatable assembly output and tracks layout/image stats; not a claim about all production backends. |
| QUERY | [pkg/core/query.blood](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/pkg/core/query.blood) | Typed subjects, phases, product facets and input/output selectors; phase enumeration is wire tags, not schedule. |
| MANIFEST | [compiler/package.blood](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/compiler/package.blood) | Compiler package dependency declarations and grouped batch ordering; test batches are marked separately. |
| RT | [std/rt/mem.blood](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/std/rt/mem.blood) | Native runtime memory intrinsics, checked allocation and restricted runtime namespace documented; requires trusted compiler/runtime. |
| SYS | [std/sys.blood](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/std/sys.blood) | Clock service abstraction; freestanding Wasm lacks Live clock, requires explicitly supplied compatible host service. |
| STD | [std/README.md](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/std/README.md) | Standard library layout and warnings about unaudited crypto. |
| VERIFY | [pkg/verify/README.md](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/pkg/verify/README.md) | Finite model, safety tests, bounded/sample/unknown/violated/proved verdicts and reproducible witness tools. |
| WORKFLOW | [docs/compiler-workflow.md](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/docs/compiler-workflow.md) | Development/release, --emit ir, focused tests, version and cache rules; commands are upstream instructions not executed. |
| TARGETS | [docs/targets.md](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/docs/targets.md) | Target table: freestanding Wasm UI CI, WASI cross-compile no linked syscalls, macOS ARM64 CI, iOS staticlib or IR cross-compile. |
| INVARIANTS | [docs/invariants.md](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/docs/invariants.md) | Canonical ownership of passes, cache keys and typed tracked queries; invariants declared by upstream. |
| LANG | [skills/blood/references/language.md](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/skills/blood/references/language.md) | Namespace, visibility, syntax and type surface; treat planned semantics as future until pinned source agrees. |
| BOOT | [tools/k2-stage2.sh](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/tools/k2-stage2.sh) | Stage1 to stage2 self-build gate and stage2 fresh-app test; script documents 14 GiB default peak-RSS cap, not observed use. |
| SEED | [.github/release/seed.json](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/.github/release/seed.json) | v0.0.22 seed identities per supported platform; older pin dispatcher rules differ from seed bootstrap. |
| TOOLS | [tools/README.md](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/tools/README.md) | Conformance, differential fuzz, packaging and bootstrap script locations. |
| SEC | [.github/SECURITY.md](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/.github/SECURITY.md) | Pre-alpha checker gaps, unaudited crypto/TLS, native code trusted; security findings private. |
| LIC | [LICENSE](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/LICENSE) | MIT upstream license and Anomaly copyright; no upstream source copied here. |
| BENCH | [bench/wasm/README.md](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/bench/wasm/README.md) | Freestanding ABI benchmark; allocations outside timed region; excludes browser and physical iPhone qualification. |
| OVERVIEW | [README.md](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/README.md) | Public language scope, tooling, claimed benchmark figures, supported host prerequisites and warnings. |
| EFFECT-DOC | [docs/guide/effects.md](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/docs/guide/effects.md) | Typed needs, fails and provider composition rules; actual observed diagnostics may differ from documentation. |

## Architecture implications

- The canonical AST/wire identity is a design concern: changes in syntax or serial ordering can affect cached identity beyond parser acceptance.
- Name resolution and type/effects/ownership have separate owners. Do not implement a separate semantic engine to work around an error; locate the rejected condition and its source.
- The BIR verifier and ordinary compiler acceptance are distinct from the user-facing finite-model testing library. Proof of a BIR rewrite does not prove the source-level application is correct.
- Native direct dev and LLVM release pathways must be inspected/checked independently; changing a target or optimization level may change behavior.
- Build graph, dependency tracking, serialized definitions and caches affect reproducibility. Record both actual artifact identity and prior/fresh state.
- Standard library/runtime/C ABI/host capabilities form trust boundaries. Archive and linker support depend on target; a portable format is not an unrestricted host.

Next research: inspect complete relevant functions, callers, tests and target profiles in the same pinned checkout. Do not infer undocumented generality from an excerpt.
