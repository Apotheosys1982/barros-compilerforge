# Open research questions

| ID | Question / missing proof | Next evidence (requires applicable authority) |
|---|---|---|
| O1 | Complete lexer to parser to semantic to ownership dataflow and specific function call edges | Read complete source and call sites; reconcile tests and actual pass scheduling. |
| O2 | Exact BIR-to-target pathway per development/release/optimization profile | Inspect stage, linker and target sources; compare emitted IR and artifacts after approval. |
| O3 | Actual bootstrap chain, cache state and resource peak on 8 GB Apple Silicon | Verify checksums, seed, build prerequisites, cold/warm receipts; no installation in Genesis. |
| O4 | Targeted diagnostic stability, memory safety and effect enforcement | Known-answer accept/reject cases under approved isolated toolchain; do not treat types as sandbox. |
| O5 | Browser execution, offline load and compilation inside browser | Separate prebuilt Wasm, offline handling, host imports and source-to-Wasm in browser. Physical iPhone unknown. |
| O6 | End-to-end comparable performance on chosen kernel | Reference/candidate exact output first; full cost accounting. |
| O7 | Security, native dependencies and licensing of future derivatives | Review actual dependency graph and license inventory; no production crypto/TLS. |
| O8 | Independent skill usability and agent reconstruction | Fresh reviewer follows repository instructions without conversation, records failures; individual skills unexecuted. |

All open. A path's existence or upstream test is not qualification by CompilerForge.
