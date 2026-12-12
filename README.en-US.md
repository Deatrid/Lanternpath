<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# Lanternpath


![ЯЗЫК](assets/language-label-ru.png)[![РУССКИЙ — switch to Russian](assets/language-ru-inactive.png)](README.md)![LANGUAGE](assets/language-label-en.png)![ENGLISH (US) — current language](assets/language-en-active.png)

**Page language:** English (US)

**Page type:** Project home · **Navigation:** [Home](README.en-US.md) · [Documentation](docs/README.en-US.md)

**Lanternpath** is a small portable application for reading the [Debian Personal Setup Guide](https://github.com/Deatrid/Debian-Personal-Setup-Guide) without a permanent internet connection.

Planned distribution formats are **AppImage for Linux** and a **portable EXE for Windows**. The application is intended to provide convenient access to a selected, pinned version of the guide. The technology stack and packaging implementation have not yet been selected.

> **Current status:** the initial governance and repository foundation is established. The application, interface, documentation import, and release builds have not been implemented.

## Purpose

Lanternpath separates the guide's content from the way readers access it. Debian Personal Setup Guide remains the authoritative source of instructions. Lanternpath will package a reviewed snapshot of that material with the application so that core reading, navigation, and search work offline.

The project follows an independently authored, Clean Room-inspired workflow and studies Moonwell's functional interface principles at a conceptual level. Source files, code, graphics, and distinctive visual compositions from those projects are not transferred.

## Principles

- **Offline-first:** core reading does not depend on a network connection, remote fonts, CDNs, or third-party services.
- **Trustworthy content:** the documentation snapshot's version, source, provenance, and checksums must be verifiable.
- **Practicality:** the interface helps readers find and follow instructions instead of distracting them with decoration.
- **Accessibility:** keyboard navigation, readable typography, clear states, and scaling are requirements, not late additions.
- **Clean Room:** requirements and implementation are developed independently; external sources may be studied, but protected expression is not copied without a lawful basis.
- **Traceability:** original and third-party materials remain distinguishable, with explicit licensing and provenance records.

## Documentation

Russian is the primary language. Documents are grouped by page type and purpose; this page links only to English (US) documentation pages.

[Open the English (US) documentation index](docs/README.en-US.md).

## Initial validation

Python 3.11 or newer is required. The repository checks use only the Python standard library.

```sh
python3 -m unittest discover --start-directory tests --verbose
python3 scripts/check_project.py
```

Refresh SHA-256 values for existing entries after changes:

```sh
python3 scripts/check_project.py --update-provenance
python3 scripts/check_project.py
```

Before refreshing the register, add an entry for every new file and choose its correct classification. The updater deliberately does not invent an author, licence, or origin.

## Licence

Original Lanternpath materials are distributed under GNU GPL version 3 only (`GPL-3.0-only`), unless a specific material states otherwise. The complete, unmodified licence text is provided in [LICENSE](LICENSE). The Debian Personal Setup Guide snapshot and future third-party dependencies must be accounted for separately; Lanternpath's root licence does not relicense other people's materials.
