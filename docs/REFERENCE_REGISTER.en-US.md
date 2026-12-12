<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# Reviewed References and Concepts Register

**Review date:** 2026-12-12 · **Status:** initial record  

![ЯЗЫК](../assets/language-label-ru.png)[![РУССКИЙ — switch to Russian](../assets/language-ru-inactive.png)](REFERENCE_REGISTER.ru.md)![LANGUAGE](../assets/language-label-en.png)![ENGLISH (US) — current language](../assets/language-en-active.png)

**Page language:** English (US)

**Page type:** Reference and concepts register · **Navigation:** [Home](../README.en-US.md) · [Documentation](README.en-US.md)

This register records the public materials reviewed while forming Lanternpath and the ideas extracted at a conceptual level. An entry does not grant permission to copy source files or protected expression.

## 1. Debian Personal Setup Guide

**Source:** [Deatrid/Debian-Personal-Setup-Guide](https://github.com/Deatrid/Debian-Personal-Setup-Guide), `main` at commit `e334c75e13503b2ec012eca508bfca3deecdeaf7` (snapshot dated 2026-12-10); examined on 2026-12-12.

Reviewed:

- [README.md](https://github.com/Deatrid/Debian-Personal-Setup-Guide/blob/e334c75e13503b2ec012eca508bfca3deecdeaf7/README.md) — purpose, structure, and entry point;
- [PROJECT_PRINCIPLES.ru.md](https://github.com/Deatrid/Debian-Personal-Setup-Guide/blob/e334c75e13503b2ec012eca508bfca3deecdeaf7/PROJECT_PRINCIPLES.ru.md) — Clean Room, sources, language, authorship, and licensing;
- [QUALITY_ASSURANCE.ru.md](https://github.com/Deatrid/Debian-Personal-Setup-Guide/blob/e334c75e13503b2ec012eca508bfca3deecdeaf7/QUALITY_ASSURANCE.ru.md) — verification of technical claims, commands, sequence, and localisation;
- [SPDX_POLICY.ru.md](https://github.com/Deatrid/Debian-Personal-Setup-Guide/blob/e334c75e13503b2ec012eca508bfca3deecdeaf7/SPDX_POLICY.ru.md) and [PROVENANCE.toml](https://github.com/Deatrid/Debian-Personal-Setup-Guide/blob/e334c75e13503b2ec012eca508bfca3deecdeaf7/PROVENANCE.toml) — classification, attribution, and integrity;
- [CI_TRUST_MODEL.ru.md](https://github.com/Deatrid/Debian-Personal-Setup-Guide/blob/e334c75e13503b2ec012eca508bfca3deecdeaf7/CI_TRUST_MODEL.ru.md) — CI permission boundaries.

**Also reviewed on 2026-12-12:** the repository's active rulesets are `Protect main` (ID `28929783`), `Protect archives` (ID `28929959`), and `Protect archive source pins` (ID `29191366`). The `main` ruleset requires Pull Requests and the strict `Validate project documentation` status check, prohibits force pushes and deletion, and has no bypass actors. Archive rules use a separate snapshot-integrity status check and also have no bypass actors.

**Concepts adopted:** source discipline, verification of commands and claims, explicit separation of facts from unverified material, separate language editions, strict notices, and per-file traceability. For Lanternpath, no permanent archive branch is created in advance; the release model will be decided separately, likely using version tags and release artifacts.

**Not transferred:** guide pages in the initial commit, scripts, configuration, tests, registers, or Git history. Content will later arrive as a separately controlled snapshot with an upstream SHA and preserved source attribution and licence.

## 2. Moonwell

**Source:** [Deatrid/Moonwell](https://github.com/Deatrid/Moonwell), `main` at commit `f8c5d4f2d66a39c3869c9c6c867c8ed370b21325` (snapshot dated 2026-12-09); examined on 2026-12-12.

Reviewed:

- [PROJECT_PRINCIPLES.md](https://github.com/Deatrid/Moonwell/blob/f8c5d4f2d66a39c3869c9c6c867c8ed370b21325/docs/PROJECT_PRINCIPLES.md) — independent development, staged workflow, and interface criteria;
- [INTERFACE_CONCEPTS.md](https://github.com/Deatrid/Moonwell/blob/f8c5d4f2d66a39c3869c9c6c867c8ed370b21325/docs/INTERFACE_CONCEPTS.md) — user task, hierarchy, and concept states;
- [PROJECT_STRUCTURE.md](https://github.com/Deatrid/Moonwell/blob/f8c5d4f2d66a39c3869c9c6c867c8ed370b21325/docs/PROJECT_STRUCTURE.md) — structure without premature empty directories or technology commitments;
- [SPDX_POLICY.md](https://github.com/Deatrid/Moonwell/blob/f8c5d4f2d66a39c3869c9c6c867c8ed370b21325/docs/SPDX_POLICY.md), [QUALITY_ASSURANCE.md](https://github.com/Deatrid/Moonwell/blob/f8c5d4f2d66a39c3869c9c6c867c8ed370b21325/docs/QUALITY_ASSURANCE.md), [VALIDATION_POLICY.md](https://github.com/Deatrid/Moonwell/blob/f8c5d4f2d66a39c3869c9c6c867c8ed370b21325/docs/VALIDATION_POLICY.md), and [ASSET_PROVENANCE.md](https://github.com/Deatrid/Moonwell/blob/f8c5d4f2d66a39c3869c9c6c867c8ed370b21325/docs/ASSET_PROVENANCE.md) — notices, testing, and asset provenance;
- [CI workflow](https://github.com/Deatrid/Moonwell/blob/f8c5d4f2d66a39c3869c9c6c867c8ed370b21325/.github/workflows/project-validation.yml) — minimum permissions and validation without publishing.

**Also reviewed on 2026-12-12:** the active `Moonwell main branch protection` ruleset (ID `28950821`) applies to `refs/heads/main`: it requires Pull Requests, the strict `Validate repository, SPDX, and documentation` status check, resolved review conversations, dismissal of stale approvals, and prohibits non-fast-forward updates and branch deletion. It has no bypass actors.

**Concepts adopted:** function before decoration, clear hierarchy, predictable states, responsiveness, accessibility, proportionate complexity, separation of specification and implementation, and no fictitious infrastructure.

**Not transferred:** HTML/CSS/JavaScript, components, demos, icons, SVG illustrations, palettes, compositions, sound concepts, or Moonwell's exact visual system. Lanternpath's visual identity will be designed independently.

## 3. Official technical references

- [SPDX: GPL-3.0-only](https://spdx.org/licenses/GPL-3.0-only.html) — exact licence identifier and distinction from the `or-later` variant.
- [GNU GPL version 3](https://www.gnu.org/licenses/gpl-3.0.txt) — official licence text.
- [GitHub Actions: Secure use reference](https://docs.github.com/en/actions/reference/security/secure-use) — reducing third-party action risk and pinning to a full commit SHA.
- [actions/checkout v7.0.1](https://github.com/actions/checkout/releases/tag/v7.0.1) — checkout action version pinned in CI by commit SHA.

## 4. Method note

The concepts have been restated as independent Lanternpath requirements in original wording. Implementations and artistic decisions from the source projects are not used as adaptation inputs. Clean Room is a development discipline here, not a legal opinion.
