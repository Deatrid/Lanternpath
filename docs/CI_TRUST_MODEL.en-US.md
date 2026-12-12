<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# CI and GitHub Trust Model

**Status:** initial policy · **Version:** 0.1 · **Date:** 2026-12-12  

![ЯЗЫК](../assets/language-label-ru.png)[![РУССКИЙ — switch to Russian](../assets/language-ru-inactive.png)](CI_TRUST_MODEL.ru.md)![LANGUAGE](../assets/language-label-en.png)![ENGLISH (US) — current language](../assets/language-en-active.png)

**Page language:** English (US)

**Page type:** CI and GitHub trust policy · **Navigation:** [Home](../README.en-US.md) · [Documentation](README.en-US.md)

## 1. Purpose

CI validates the repository and validator tests. Until the application is implemented, the workflow does not build AppImage or EXE files and does not claim to test a GUI.

## 2. Minimum workflow permissions

- Events: `push`, `pull_request`, and manual `workflow_dispatch`.
- `GITHUB_TOKEN` permissions: `contents: read` only.
- The workflow receives no secrets, does not publish releases, and does not modify branches.
- It uses ordinary `pull_request`, not the privileged `pull_request_target` event.
- Checkout does not persist credentials in the local Git configuration (`persist-credentials: false`).
- The GitHub Action is pinned to a full commit SHA rather than a movable tag.
- The workflow does not publish, deploy, or push commits.

## 3. Current CI checks

1. Runs the validator's Python unit tests.
2. Checks required files, SPDX headers, classifications, and the provenance register.
3. Verifies file and LICENSE SHA-256 values.
4. Checks local Markdown links, including both the image source and outer destination of a nested linked image.
5. Validates PNG structure: chunk order and termination, CRCs, dimensions, compressed image data, and scanline filters.

The single required status context is named `Validate repository and project policy`.

## 4. Main branch protection

The remote GitHub repository has already been created. A check on 2026-12-12 returned an empty list of repository rulesets. The available read permissions did not allow classic branch protection to be confirmed. Therefore, protection of `main` is **unverified**: these results prove neither the presence nor the absence of legacy branch protection. Before the first merge, manually inspect `Settings → Rules → Rulesets` and `Settings → Branches`. If no protection is configured, enable an active ruleset for `refs/heads/main` with the following requirements:

- changes to `main` must arrive through Pull Requests;
- required strict status check: `Validate repository and project policy`; the check must apply to the current HEAD and the branch must be up to date with its base;
- force pushes and deletion of the main branch are prohibited;
- all review conversations must be resolved; stale approvals must be dismissed after new changes if approvals become required in the future;
- a personal repository with one maintainer may require zero approvals; revisit this when independent maintainers join;
- the owner is not granted a default bypass.

GitHub settings are outside the local repository. Verify them again after applying the rules and record the result in the maintenance log.

## 5. Trust boundary

Scripts and tests running on a modifiable Pull Request are treated as untrusted code. CI therefore provides no secrets or write permissions. Future release workflows must be separated from Pull Request validation, use minimum permissions, and receive a separate audit.

Until a release process exists, do not create signing tokens, keys, publishing secrets, or automatic application updates.
