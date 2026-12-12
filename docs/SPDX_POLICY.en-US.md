<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# SPDX and Provenance Policy

**Status:** normative policy · **Version:** 0.1 · **Date:** 2026-12-12  

![ЯЗЫК](../assets/language-label-ru.png)[![РУССКИЙ — switch to Russian](../assets/language-ru-inactive.png)](SPDX_POLICY.ru.md)![LANGUAGE](../assets/language-label-en.png)![ENGLISH (US) — current language](../assets/language-en-active.png)

**Page language:** English (US)

**Page type:** Licensing and provenance policy · **Navigation:** [Home](../README.en-US.md) · [Documentation](README.en-US.md)

## 1. Purpose

This policy governs authorship, licensing, and file provenance in Lanternpath. It applies to the entire Git file inventory and must not be bypassed through unknown extensions, unregistered files, or whole-directory exclusions.

## 2. Original materials

The exact SPDX identifier for original project materials is `GPL-3.0-only`. Supported text files must carry the following in their opening comment:

```text
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
```

The year and rights holder must reflect actual contribution information. Repository ownership must not be used to automatically assign authorship to every incoming file without review.

## 3. LICENSE exception

The root `LICENSE` contains the complete, unmodified text of GNU GPL version 3. It is classified as `license-text` and does not receive a fictitious Lanternpath `SPDX-FileCopyrightText` notice. Its exact SHA-256 is pinned in `SPDX_POLICY.toml`.

## 4. Third-party materials and upstream content

Third-party material is admitted only after reviewing the right to distribute it, exact licence terms, compatibility, source, and required attribution. It must not be relabelled as Lanternpath-original or automatically relicensed under `GPL-3.0-only`.

A third-party file requires an exact-path entry in `SPDX_POLICY.toml` containing its classification, reason for inclusion, HTTPS source, SPDX License Expression, and actual copyright notices. Unknown formats are not silently skipped.

A Debian Personal Setup Guide snapshot is classified separately from original Lanternpath code. Record the upstream repository, full commit SHA, each file path, upstream notices, and checksums. Preserve the source licence and attribution. These requirements apply to a future import; the initial repository contains no guide pages.

## 5. Provenance and integrity register

`PROVENANCE.toml` contains per-file records for every Git file except `PROVENANCE.toml` itself. An original-file record includes its path, `project-original` classification, copyright information, `GPL-3.0-only`, `created-for-project` origin, and SHA-256.

Self-hashing is excluded to avoid a circular dependency. The register itself carries SPDX notices and is anchored by Git history, its blob SHA, and the commit that updates it.

Every new file must have an entry before validation can pass. Non-original files require an appropriate classification and source and licence fields. The update script may recalculate SHA-256 values for known entries, but it does not assign authors, licences, or origins automatically.

## 6. Unknown formats and media

The initial check targets text formats that support comments. Before binary materials are introduced, extend the policy and validator: use exact `.license` sidecars, a separate media provenance register where justified, and record type, category, creator, rights holder, date, purpose, source, licence terms, and digest.

Media directories are not created until a specific reviewed resource exists. External fonts, icons, illustrations, and sounds are not added for decoration alone.

Raster assets use an exact PNG file and a TOML `<asset>.license.toml` sidecar. The sidecar records the asset path, MIME type, classification, origin, licence, rights holder, purpose, and image SHA-256. PNG files and sidecars are registered separately in `PROVENANCE.toml`; the validator checks the PNG signature, metadata, and digest.

## 7. Validation limits

The automated validator checks metadata presence and consistency and verifies checksums. It does not prove lawful use, ownership of rights, licence compatibility, authenticity of an external source, or actual authorship. Those matters require separate review and documentation.
