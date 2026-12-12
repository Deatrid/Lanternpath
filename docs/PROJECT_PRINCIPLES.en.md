<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# Lanternpath Project Principles

**Status:** initial normative document · **Version:** 0.1 · **Date:** 2026-12-12  
**Primary edition:** Russian · **Russian edition:** [Основные принципы](PROJECT_PRINCIPLES.ru.md)

## Purpose

Lanternpath is a portable application for reading Debian Personal Setup Guide offline. It is intended to make step-by-step instructions easier to access, help readers navigate the guide, and keep core workflows usable without an internet connection.

The project does not replace the guide's source repository or become an alternative place to edit its technical content. Debian Personal Setup Guide remains the authoritative source; Lanternpath is responsible for packaging, presentation, and convenient offline access to a pinned version.

The initial target distribution formats are AppImage for Linux and a portable EXE for Windows. These are outcome requirements, not a decision about the programming language, UI framework, or build system.

## 1. Independent development and Clean Room

Lanternpath follows a Clean Room-inspired workflow: observed needs and permitted references are translated into independently written requirements, specifications, and implementation.

- Public standards, official documentation, licences, APIs, documented software behaviour, and general functional ideas may be studied.
- Facts and requirements are expressed in original wording. Where material, the source, version, access date, and limits of applicability are recorded.
- Code, text, images, fonts, icons, sounds, compositions, and other protected materials are not copied or adapted without a verified lawful basis and compliance with the rights holder's terms.
- A general purpose or interaction pattern may be studied; its specific artistic, textual, or programmatic expression is not automatically transferred.
- Substantial changes begin with a user need and acceptance criteria, followed by an independent specification, implementation, and verification.
- The origin of every included material must be explainable and recorded in the relevant register.

Studying Debian Personal Setup Guide as the authoritative content source does not mean copying its source files into Lanternpath's initial foundation. A future guide snapshot will be imported separately, with the upstream commit, file list, licence, and checksums recorded.

The study of Moonwell is limited to functional design concepts: clear hierarchy, predictable states, proportionate complexity, accessibility, and the sequence “specification → implementation → verification → audit”. Moonwell's specific components, code, SVGs, images, compositions, and visual system are not transferred. Lanternpath's artistic direction will be defined independently.

Here, Clean Room describes a working method; it is not a legal certification and does not guarantee the absence of all legal risks.

## 2. Offline operation and content trust

- Core reading, section navigation, and local search must work without network access.
- The application must not require remote fonts, CDNs, telemetry, analytics, or third-party services for basic operation.
- Bundled material represents a specific documentation snapshot pinned to an immutable Git commit of the upstream repository.
- Users must be able to identify the content source and version. A stale snapshot must not be hidden or presented as silently synchronised.
- Network updates are not a prerequisite for launching or reading. Any future update mechanism requires a separate specification and authenticity and integrity checks.

## 3. Practical and accessible interface

Every interface element must support a reading or navigation task. Priorities:

1. Readability and clear structure take precedence over decoration.
2. Section titles, navigation, and reading state must be understandable without guesswork.
3. Equivalent controls must behave consistently and predictably.
4. Core operations must support keyboard input and visible focus.
5. Contrast, text scaling, semantics, and sensible reduced-motion behaviour must be considered during design.
6. The interface adapts to window sizes and information density; it must not merely shrink a desktop layout.
7. Animation, sound, illustrations, and decorative metrics are optional and must not obscure or replace content.
8. Implementation complexity and dependency count must be proportionate to their actual value.

These principles develop Moonwell's general functional approach without transferring its specific aesthetic or visual decisions.

## 4. Technical content accuracy

Lanternpath presents the guide's content, but packaging must not create the false impression that it automatically validates every instruction.

- Technical claims in the upstream guide should have verifiable sources where needed.
- Commands, options, versions, warnings, and applicability conditions must not be silently changed during import.
- Automated structure and integrity checks do not replace practical verification of instructions.
- PASS, FAIL, BLOCKED, and NOT RUN statuses must be used literally; tests that were not performed must not be reported as successful.
- Known snapshot or application limitations must be stated explicitly.

## 5. Localisation

Russian is the primary language for Lanternpath's normative documents. English documents are published separately and must preserve the same meaning, restrictions, and technical identifiers.

The Debian Personal Setup Guide content retains the upstream project's structure and language editions. Lanternpath must not automatically translate commands, paths, package names, options, versions, or identifiers. Incomplete translations must be clearly marked.

## 6. Authorship, licensing, and provenance

- Original Lanternpath materials carry `SPDX-FileCopyrightText` and `SPDX-License-Identifier` where the format supports comments.
- Original project materials use `GPL-3.0-only`.
- The unmodified licence text is kept in the root `LICENSE` and does not receive a fictitious project authorship notice.
- Upstream guide content, third-party libraries, and future media are not presented as Lanternpath-original material. Their licences and attributions remain separate.
- `SPDX_POLICY.toml` defines exact exceptions and classifications; `PROVENANCE.toml` connects files to their origin and SHA-256 digests.
- An integrity register does not replace rights and licence-compatibility review.

## 7. Changing foundational decisions

Changes to the purpose, distribution platforms, content source, licensing, Clean Room process, or offline boundary are recorded in the decision log. Substantial changes go through specification, implementation, verification, and manual audit. Architecture, frameworks, and build systems are not selected until requirements exist that allow an evidence-based comparison.
