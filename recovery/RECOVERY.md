# Independent recovery | Genesis

Goal: another agent can reconstruct the research environment without any prior conversation, private files or downloaded compiler. Recovery is read-only. No toolchain installation is required to inspect Genesis.

1. Open https://github.com/Apotheosys1982/barros-compilerforge and resolve current full commit. If an operator specifies a revision, recover that exact immutable SHA rather than latest.
2. Use an approved Git read-only environment to retrieve the public files. Example only: `git clone https://github.com/Apotheosys1982/barros-compilerforge.git <new-directory>`; `git rev-parse HEAD`; `git ls-tree -r --name-only HEAD`. For a pinned revision, check out that SHA detached only in the new directory; never modify the operator checkout.
3. Compare actual tracked files with verification/file-inventory.json (includes itself and post-commit receipt exception if declared), read BLACKBOX.json and receipts; record actual missing/extra paths. Read AGENTS.md, UPSTREAM.md, docs/ARCHITECTURE.md, ROADMAP.md, research/sources.json, skills/registry.json and verification/ACCEPTANCE.md.
4. Randomly choose source IDs LEX, OWN-FLOW, EFFECT, PROVE, TARGETS and BOOT; retrieve pinned URLs and compare path, blob SHA and bounded findings. Other agents may select more; do not assume complete code audit.
5. Resolve any task to one or more discoverable SKILL.md specs by registry ID. List selected activation, required inputs, outputs, failure and acceptance. Use experiments/fixtures.json and contract; stop at research unless separate implementation authority exists.
6. Return immutable reviewed commit and inventory, missing sources, contradictions, selected skills, receipt and limits using receipts/receipt-schema.json. A fresh independent reviewer completes verification/REVIEW-PACKET.md and reports to John. No automatic acceptance.

Public docs can be recovered using GitHub file API instead of Git clone; label the route actually used. For future build recovery, verify seed/checksum, OS/ISA/linker, cache separation, dependencies, source/artifact identity and actual clean-host behavior. Never assume cached same-host result or document readback proves compiler rehydration. Keep original records, no backdated timestamps.

Optionally run `python3 verification/validate_genesis.py` in the recovered public checkout; it requires only Python standard library and does not run Blood. Compare the receipt against actual file digests and exact Git head; independent review remains a human/agent assessment.
