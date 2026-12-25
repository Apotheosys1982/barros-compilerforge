# Upstream authority and version tracking

| Field | Value |
|---|---|
| Upstream repository | [anomalyco/blood](https://github.com/anomalyco/blood) |
| Released version surveyed | [v0.0.23](https://github.com/anomalyco/blood/releases/tag/v0.0.23) |
| Exact commit | [f3fc22cb0beab5bef698feaf274a7d472deb61af](https://github.com/anomalyco/blood/commit/f3fc22cb0beab5bef698feaf274a7d472deb61af) |
| Root tree | 1837bf45c5913f4dbf947c8503bcf0dd1540f6aa |
| Release published UTC | 2026-12-25T08:48:55Z |
| Review date | December 25, 2026 |
| Seed at pinned revision | v0.0.22, as recorded in .github/release/seed.json (not executed) |
| License | [MIT, copyright 2026 Anomaly](https://github.com/anomalyco/blood/blob/f3fc22cb0beab5bef698feaf274a7d472deb61af/LICENSE) |
| State | Source/reference inspection; no toolchain installed or qualified |

Blood is an upstream self-hosting compiler and systems-language project. The upstream license governs its code; preserving copyright and license notices is required for any later copying or substantial derived distribution. This repository contains original research/specifications and links, no vendored source, no claimed affiliation. No BARROS source license has been granted at Genesis.

## Version policy

Pin a full commit and separately verify tag identity, release archive checksums, toolchain selected at runtime, host/linker and cache identity before any authorized build. Never silently follow dev or latest. Read release notes, migration instructions, source changes, security policy and known gaps; retain a diff and new authorization before replacing an accepted baseline. Upstream docs can lag the release; compare source and actual diagnostics instead of assuming documented planned behavior is active.

See [source records](research/sources.json), [release research](research/BLOOD-RELEASE-INTELLIGENCE.md) and [architecture map](research/BLOOD-SUBSYSTEM-MAP.md).
