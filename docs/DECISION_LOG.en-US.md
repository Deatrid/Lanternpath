<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# Lanternpath Decision Log

**Status:** initial decisions · **Date:** 2026-12-12  

![ЯЗЫК](../assets/language-label-ru.png)[![РУССКИЙ — switch to Russian](../assets/language-ru-inactive.png)](DECISION_LOG.ru.md)![LANGUAGE](../assets/language-label-en.png)![ENGLISH (US) — current language](../assets/language-en-active.png)

**Page language:** English (US)

**Page type:** Project decision log · **Navigation:** [Home](../README.en-US.md) · [Documentation](README.en-US.md)

## LANTERN-DEC-001 — Application purpose

- **Status:** accepted.
- **Decision:** Lanternpath is a small portable application for reading Debian Personal Setup Guide offline.
- **Rationale:** convenient access to a step-by-step guide without a permanent internet connection.
- **Consequence:** the upstream repository remains the authoritative content source; Lanternpath packages a pinned snapshot.

## LANTERN-DEC-002 — Target formats

- **Status:** accepted as an outcome; implementation details deferred.
- **Decision:** AppImage for Linux and a portable EXE for Windows.
- **Deferred:** CPU architectures, GUI stack, application language, and packaging tools.

## LANTERN-DEC-003 — Clean Room-inspired workflow

- **Status:** accepted.
- **Decision:** use independent requirements and implementation, verifiable references, traceability, and legal review of included material.
- **Limit:** studying functional ideas from Debian Personal Setup Guide and Moonwell does not mean transferring their files, code, text, or expressive elements.

## LANTERN-DEC-004 — Language model

- **Status:** accepted.
- **Decision:** Russian is the primary language for normative documents; English is maintained in separate synchronised files.
- **Upstream content:** retains its own structure and language editions.

## LANTERN-DEC-005 — Licence for original materials

- **Status:** accepted for the initial foundation.
- **Decision:** GNU GPL v3 only, SPDX `GPL-3.0-only`.
- **Limit:** third-party and upstream materials retain their own terms; the root LICENSE does not relicense them.

## LANTERN-DEC-006 — Offline boundary

- **Status:** accepted.
- **Decision:** reading, navigation, and search through bundled content must work offline.
- **Deferred:** online updates, synchronisation, accounts, cloud storage, and telemetry; they are outside the initial model.

## LANTERN-DEC-007 — Technology neutrality

- **Status:** accepted.
- **Decision:** do not select a framework, language, storage, bundler, or packaging stack until sufficient requirements exist.
- **Rationale:** avoid infrastructure without a confirmed purpose.

## LANTERN-DEC-008 — Clean initial history

- **Status:** accepted.
- **Decision:** Lanternpath starts as an independent repository with new Git history. Existing files, directories, images, code, and commits from Debian Personal Setup Guide and Moonwell are not transferred.

## LANTERN-DEC-009 — Localised GitHub and documentation pages

- **Status:** accepted.
- **Decision:** the repository home page has two standalone editions: Russian `README.md` and English (US) `README.en-US.md`. Documentation has separate `docs/README.ru.md` and `docs/README.en-US.md` indexes that group pages by type and purpose.
- **Navigation:** every page identifies its language and type, links to the home page and documentation in the current locale, and provides a switch to the language pair of the same page. Switching page type preserves the locale; switching locale preserves the page type.
- **Rationale:** Russian is the primary localisation; separate pages and indexes make language ownership explicit and avoid mixed-language lists.

## LANTERN-DEC-010 — Button-based GitHub locale selector

- **Status:** accepted.
- **Decision:** repository home pages and all documentation pages use the same compact four-segment local bar: “ЯЗЫК”, “РУССКИЙ”, “LANGUAGE”, and “ENGLISH (US)”. The active locale is blue and non-linked; the inactive button links to the corresponding page in the other locale.
- **Rationale:** consistent, visible navigation without JavaScript, remote images, or remote fonts. PNG is used because SVG may not render in Firefox when viewing GitHub.
- **Traceability:** each PNG has an individual `.license.toml` sidecar; images and sidecars are registered separately in `PROVENANCE.toml`.
