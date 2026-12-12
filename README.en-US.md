<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# Lanternpath

![ЯЗЫК](assets/language-label-ru.png)[![РУССКИЙ — switch to Russian](assets/language-ru-inactive.png)](README.md)![LANGUAGE](assets/language-label-en.png)![ENGLISH (US) — current language](assets/language-en-active.png)

**Page language:** English (US)

**Page type:** Project home · **Navigation:** [Home](README.en-US.md) · [Documentation](docs/README.en-US.md)

**A portable offline reader for Debian Personal Setup Guide.**

Lanternpath targets Linux and Windows. Each release is intended to include a specific, pinned snapshot of the guide so that reading, section navigation, and local search work without a network connection. Planned distribution formats are **AppImage for Linux** and a **portable EXE for Windows**. The technology stack and packaging process have not yet been selected.

## Current status

The initial governance and repository foundation is in place. Requirements for content, localisation, offline operation, licensing, and material provenance are documented.

**Not yet implemented:**

- The application and its interface.
- Guide snapshot import.
- In-app offline navigation and local search.
- AppImage and portable EXE builds.

No installable files or releases are available yet.

## Purpose and content source

[Debian Personal Setup Guide](https://github.com/Deatrid/Debian-Personal-Setup-Guide) remains the authoritative source of instructions. Lanternpath is not a separate edition of the guide and does not replace its source repository. It will bundle a specific version of the material, pinned to an immutable upstream commit, while preserving its structure, authorship, licences, and checksums.

The snapshot source and version must be visible in the application. Content must not silently change as a movable branch advances: every import and update requires a separately pinned revision and validation.

## Principles

- **Offline operation:** reading, section navigation, and local search do not depend on a network connection, CDN, remote fonts, or third-party services.
- **Content integrity:** the snapshot version, source, file inventory, provenance, and checksums must be verifiable.
- **Practicality:** the interface helps readers find and use instructions without distracting decoration.
- **Accessibility:** keyboard navigation, readable typography, visible focus, clear states, and scaling are considered from the start.
- **Independent development:** requirements and implementation are authored independently. Only general functional principles are studied from Moonwell; its code, text, graphics, and specific visual decisions are not transferred.
- **Traceability:** original, upstream, and third-party materials remain distinguishable, with explicit licensing, authorship, and provenance records.

## Documentation

Russian is the primary language. Documents are grouped by purpose; the index links to English (US) pages only.

[Open the English (US) documentation index](docs/README.en-US.md).

## Repository validation

These commands validate the Lanternpath source repository and documentation. They **do not launch the application**. Python 3.11 or newer is required; the checks use only the Python standard library.

```sh
python3 -m unittest discover --start-directory tests --verbose
python3 scripts/check_project.py
```

Refresh SHA-256 values for existing files after changes:

```sh
python3 scripts/check_project.py --update-provenance
python3 scripts/check_project.py
```

Before refreshing the register, add an entry for every new file and choose its correct classification, licence, and origin. The updater deliberately does not invent this information.

## Licence

Original Lanternpath materials are distributed under GNU GPL version 3 only (`GPL-3.0-only`), unless a specific material states otherwise. The complete, unmodified licence text is provided in [LICENSE](LICENSE). The Debian Personal Setup Guide snapshot and future third-party dependencies are accounted for separately: Lanternpath's root licence does not relicense other people's materials.
