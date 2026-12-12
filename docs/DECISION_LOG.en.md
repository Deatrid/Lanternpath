<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# Lanternpath Decision Log

**Status:** initial decisions · **Date:** 2026-12-12  
**Russian edition:** [Журнал проектных решений](DECISION_LOG.ru.md)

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
