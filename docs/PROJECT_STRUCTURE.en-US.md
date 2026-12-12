<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# Lanternpath Repository Structure

**Status:** initial structure specification · **Version:** 0.2 · **Date:** 2026-12-12

![ЯЗЫК](../assets/language-label-ru.png)[![РУССКИЙ — switch to Russian](../assets/language-ru-inactive.png)](PROJECT_STRUCTURE.ru.md)![LANGUAGE](../assets/language-label-en.png)![ENGLISH (US) — current language](../assets/language-en-active.png)

**Page language:** English (US)

**Page type:** Repository structure specification · **Navigation:** [Home](../README.en-US.md) · [Documentation](README.en-US.md)

## 1. Organisation principle

The repository structure must reflect responsibilities that actually exist. Directories and configuration files are not created merely “for the future”: every path needs a purpose and content, licensing, and validation rules.

## 2. Initial structure

```text
Lanternpath/
├── .github/
│   └── workflows/
│       └── project-validation.yml
├── assets/
│   ├── language-label-ru.png
│   ├── language-ru-active.png
│   ├── language-ru-inactive.png
│   ├── language-label-en.png
│   ├── language-en-active.png
│   └── language-en-inactive.png
├── docs/
│   ├── README.ru.md
│   ├── README.en-US.md
│   ├── *.ru.md
│   └── *.en-US.md
├── scripts/
│   └── check_project.py
├── tests/
│   └── test_check_project.py
├── .editorconfig
├── .gitattributes
├── .gitignore
├── LICENSE
├── README.md
├── README.en-US.md
├── SPDX_POLICY.toml
└── PROVENANCE.toml
```

This is the actual initial foundation, not a claim that the application has been implemented.

## 3. Directories intentionally deferred

- `src/` — added after the application architecture and technology are approved.
- `assets/` — contains original local PNG segments for the GitHub language selector; additional assets are added only for a concrete need.
- `content/` or `vendor/` — added when controlled import of an upstream documentation snapshot is implemented.
- `packaging/` — added after a reproducible AppImage and portable EXE packaging process is defined.
- `build/` and `dist/` — generated outputs, not source; they are not committed without a separate decision.

Do not add empty directories, placeholder files, fictitious build configurations, or unused dependencies.

## 4. Root file responsibilities

| Path | Purpose |
| --- | --- |
| `README.md`, `README.en-US.md` | Two standalone project home pages with an explicit language switch |
| `LICENSE` | Unmodified text of the selected licence |
| `SPDX_POLICY.toml` | Machine-readable licence policy and exact exceptions |
| `PROVENANCE.toml` | File inventory and SHA-256, excluding the register itself |
| `.editorconfig` | Consistent text-file settings |
| `.gitattributes` | Text line-ending normalisation and binary file types |
| `.gitignore` | Excludes local and generated files |
| `.github/workflows/` | Minimal unprivileged CI validation |
| `scripts/`, `tests/` | Repository validator and tests for the validator |
| `assets/` | Original local PNG segments for the GitHub language selector |\n| `docs/` | Normative, product, and maintenance documents |

## 5. Technology neutrality

Repository checks use Python 3.11+ and the standard library. This is a maintenance tool, not a decision about the application's language.

Do not add `package.json`, a UI framework configuration, frontend bundler, database, browser-test stack, or packaging system before requirements are approved. Every future dependency must have a concrete purpose, acceptable licence, pinned version, and rationale.

## 6. Changing the structure

A structural change is complete when the purpose of the new path is documented and the Russian and English editions, README links, SPDX policy, provenance register, validator, and its tests are updated. Changes affecting product or architectural boundaries must also be recorded in the decision log.

## 7. Localised GitHub and documentation pages

- `README.md` is the Russian repository home page; `README.en-US.md` is its complete English (US) counterpart.
- `docs/README.ru.md` and `docs/README.en-US.md` are separate documentation indexes. Each index lists only documents in its own locale and groups them by page type.
- Documents use paired filenames `<NAME>.ru.md` and `<NAME>.en-US.md`. The language and page type are identified in each page's navigation block.
- Every page links to the home page and documentation index in the current locale and provides a language switch to the corresponding page in the other locale.
- The language selector uses local PNG segments and a Markdown link on the inactive button; the active locale is highlighted in blue. Navigation requires no JavaScript, remote images, or remote fonts.
- The validator checks language pairs, indexes, page metadata, and required navigation links.
