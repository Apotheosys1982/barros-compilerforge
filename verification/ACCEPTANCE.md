# Acceptance gates | Genesis and future engineering

| ID | Requirement | Genesis status |
|---|---|---|
| D1 | Exact existing repository authority, no lost prior work; genuine commit dates | verified after publication; see receipt |
| D2 | Required root and directory structure, 15 distinct skill files/registry, named sections | documentation-check only |
| D3 | Pinned upstream release/commit/tree, source/path/blob register; limitations | source observation |
| D4 | Synthetic contracts, known answers, plans, labeled not executed | document and fixture review only |
| D5 | IP attribution and scope/privacy boundaries, no private material or compiler installation | reviewed as documentation; see receipt |
| D6 | Public README badge references and internal navigation resolve; live badge endpoint check if possible | five HTTPS badge endpoints observed HTTP 200 SVG; GitHub content readback separately |
| D7 | Public branch/tree/ref, independent file content readback, completeness and recovery | see actual publication readback receipt |
| D8 | Independent reviewer and operator acceptance | PENDING, not self-approved |
| G0 | Authorized and pinned toolchain/resource isolation | NOT RUN |
| G1 | Known-answer parity, negative controls, differential modes | NOT RUN |
| G2 | Before/after comparable performance | NOT RUN |
| G3 | Physical native/browser/offline checks as applicable | NOT RUN |
| G4 | Authorized adapter/workflow isolation and rollback | NOT RUN |
| G5 | Exact release artifact recovery and separate operator promotion | NOT RUN |

D-gates measure documentation/publication, not the compiler or skills. No compiler, SDK, executable artifact, deployment or source code integration is certified by Genesis. See [review packet](REVIEW-PACKET.md) and [file inventory](file-inventory.json). Unresolved gates remain visible; no acceptance by inference.

## CLI-style release reminder

Confirm identity and head -> compare prior scope -> validate files, source refs, skill sections and fixture schemas -> privacy and attribution -> exact public readback -> badge check -> record missing evidence -> independent review -> current operator acceptance. This human/agent checklist is not an enforcement mechanism.

Optional read-only documentation validator: `python3 verification/validate_genesis.py`. This checks inventory, specification shape and synthetic oracle consistency using standard Python; it never invokes a compiler, verifies agent execution or measures performance.
