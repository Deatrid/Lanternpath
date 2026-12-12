<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# Lanternpath Quality Assurance

**Status:** initial policy · **Version:** 0.2 · **Date:** 2026-12-12

![ЯЗЫК](../assets/language-label-ru.png)[![РУССКИЙ — switch to Russian](../assets/language-ru-inactive.png)](QUALITY_ASSURANCE.ru.md)![LANGUAGE](../assets/language-label-en.png)![ENGLISH (US) — current language](../assets/language-en-active.png)

**Page language:** English (US)

**Page type:** Quality assurance policy · **Navigation:** [Home](../README.en-US.md) · [Documentation](README.en-US.md)

## 1. Quality model

Quality is checked at several levels. Passing one automated check does not mean that the entire application or all instructions are correct.

| Level | What is checked | Initial foundation status |
| --- | --- | --- |
| Repository | Inventory, SPDX, SHA-256, links, localised pages, language pairs, and navigation | Automated checks implemented |
| Validator | Valid and invalid fixtures | Unit tests included |
| Documentation snapshot | Completeness, upstream SHA, licences, digests, languages | Not implemented |
| Content presentation | Preservation of commands, warnings, links, and structure | Not implemented |
| Application | Navigation, search, states, errors, settings persistence | Not implemented |
| Platforms | Actual AppImage and portable EXE launch | Not implemented |
| Offline mode | Reading and navigation with the network disconnected | Not implemented |
| Accessibility | Keyboard, focus, contrast, scaling, and semantics | Requirements documented; no UI yet |


GitHub page localisation checks cover the Russian home page `README.md`, the English (US) home page `README.en-US.md`, both documentation indexes, and paired `.ru.md` / `.en-US.md` files. Every page is checked for its declared language and page type, a link to its language pair, and links to the home page and documentation index in the same locale. Indexes must group documents by type and must not list documents in the other locale.


The language selector uses local PNG segments. The active locale is shown as a blue, non-linked state; the inactive locale is a linked button that opens the corresponding page. The image alternatives identify both labels and the action. Review both rendered locale states in GitHub and confirm that all links work without network-hosted assets.

## 2. Content validation

When a guide version is imported, verify its upstream commit and file set, SHA-256 digests, expected language editions, integrity of commands and code blocks, local links, licence notices, and attribution. Changes between snapshots must be reviewable in a diff.

Integrity tests confirm that data matches the pinned source; they do not confirm that every Debian command is technically correct. Practical instruction checks belong to the maintenance process of the upstream guide and must have their own status and environment information.

## 3. Interface validation

Once the application exists, acceptance criteria must cover:

- opening and reading all bundled content offline;
- correct table of contents, navigation, local search, and anchors;
- presentation of command blocks, warnings, notes, and external links;
- no silent changes to commands, options, paths, or versions;
- understandable empty, error, and boundary states;
- keyboard navigation, visible focus, contrast, and scaling;
- Russian and English localisation consistency;
- no mandatory remote resources or undeclared network requests.

Automated checks are complemented by manual verification of actual behaviour. Visual assessment is not replaced by a DOM test or screenshot.

## 4. Status values

- **PASS** — the check was actually performed and passed.
- **FAIL** — the check was performed and found a mismatch.
- **BLOCKED** — a specific obstacle prevented the check.
- **NOT RUN** — the check was not performed.

Unknown values, unverified capabilities, and unconfirmed results must not be represented as PASS.

## 5. Change completion criteria

A substantial change is ready for integration when it meets the requirements and acceptance criteria, applicable tests have actually run, manual review results are recorded, localisations are synchronised, licences and provenance of new files are checked, and limitations are described.

Until an executable application exists, CI does not claim to validate the interface, build, or portability. Those checks will be added alongside real implementation and justified tools.
