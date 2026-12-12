<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# Content and Offline Snapshot Model

**Status:** initial product specification · **Version:** 0.1 · **Date:** 2026-12-12  

![ЯЗЫК](../assets/language-label-ru.png)[![РУССКИЙ — switch to Russian](../assets/language-ru-inactive.png)](CONTENT_MODEL.ru.md)![LANGUAGE](../assets/language-label-en.png)![ENGLISH (US) — current language](../assets/language-en-active.png)

**Page language:** English (US)

**Page type:** Product and content-model specification · **Navigation:** [Home](../README.en-US.md) · [Documentation](README.en-US.md)

## 1. Lanternpath's role

Lanternpath is an offline reading tool, not a separate edition of Debian Personal Setup Guide. The [upstream repository](https://github.com/Deatrid/Debian-Personal-Setup-Guide) remains the authoritative source of instructions. Corrections and development of the instructions themselves should happen there.

The initial Lanternpath foundation intentionally contains no guide pages. Their inclusion will be a separate import operation after a specific upstream commit has been pinned and licensing, localisation, and integrity have been reviewed.

## 2. Offline snapshot model

Every application release must contain a specific guide snapshot rather than referring to a moving `main` branch at runtime.

For each snapshot, retain:

- the full upstream commit SHA;
- the upstream HTTPS repository URL and acquisition date;
- the exact list of imported files and their relative paths;
- the SHA-256 digest of every imported file;
- upstream licence, authorship, and attribution information;
- the versions and language editions included in the release;
- details of any transformation if Markdown or other source material is transformed for display.

A snapshot is ready only after file completeness, expected language editions, code and link preservation, licensing, and offline reading have been checked.

## 3. Import and update rules

1. Select a specific upstream commit; do not use a moving branch as a release identifier.
2. Review the diff against the previous snapshot and identify added, removed, and changed pages.
3. Preserve original authorship notices, SPDX information, and licence terms. Do not mark upstream pages as written for Lanternpath.
4. Do not change content, commands, or warnings during a technical import. Document and verify any necessary transformations to preserve meaning.
5. Update the snapshot manifest, digests, and localisation status.
6. Run automated checks, then manually review rendering and application behaviour with the network disconnected.
7. Record the source and new SHA in the decision log or content update log.

Errors in the upstream guide must not be silently corrected in the local copy. Report them to the upstream project. The only exception is a separate, documented presentation transformation that does not alter the source content.

## 4. Application functional boundaries

The goal is convenient reading of pinned documentation. Potential user tasks, each requiring a separate specification, include:

- opening the table of contents and navigating to a page;
- reading long instructions with stable navigation;
- searching locally through packaged content;
- recognising warnings, commands, notes, links, and applicability conditions;
- viewing the snapshot source and version;
- storing local bookmarks or reading progress where justified.

This list is not an approved public API and does not mean every feature will ship in the first version. Each feature requires acceptance criteria.

## 5. Offline boundary

Core reading, navigation, and search must not make network requests. External source references may be displayed as links, but opening them is an optional external action and must not block access to the bundled guide.

The initial model does not assume automatic updates, accounts, cross-device synchronisation, telemetry, or cloud storage. Any such capability requires a separate decision covering security, privacy, reliability, and error handling.

## 6. Platforms and packaging

Target formats are AppImage for Linux and a portable EXE for Windows. CPU architectures, GUI stack, storage format, framework, and build process have not yet been approved. Before selection, compare accessibility, portability, offline operation, size, security, platform support, and maintenance complexity.
