#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Deatrid
# SPDX-License-Identifier: GPL-3.0-only
"""Unit tests for the repository validation helpers."""

from __future__ import annotations

import hashlib
import subprocess
import tempfile
import unittest
from pathlib import Path

from scripts.check_project import (
    git_inventory,
    markdown_link_errors,
    sha256_file,
    spdx_header_errors,
    update_provenance,
)

VALID_HEADER = """<!--
SPDX-FileCopyrightText: 2026 Example Author
SPDX-License-Identifier: GPL-3.0-only
-->
"""


class SPDXHeaderTests(unittest.TestCase):
    def test_accepts_valid_opening_header(self) -> None:
        self.assertEqual(spdx_header_errors("sample.md", VALID_HEADER + "# Sample\n"), [])

    def test_rejects_missing_copyright_notice(self) -> None:
        content = "<!--\nSPDX-License-Identifier: GPL-3.0-only\n-->\n"
        errors = spdx_header_errors("sample.md", content)
        self.assertTrue(any("SPDX-FileCopyrightText" in item for item in errors))

    def test_rejects_wrong_license_identifier(self) -> None:
        content = VALID_HEADER.replace("GPL-3.0-only", "GPL-3.0-or-later")
        errors = spdx_header_errors("sample.md", content)
        self.assertTrue(any("expected GPL-3.0-only" in item for item in errors))

    def test_rejects_duplicate_license_identifiers(self) -> None:
        content = VALID_HEADER.replace("-->\n", "SPDX-License-Identifier: GPL-3.0-only\n-->\n")
        errors = spdx_header_errors("sample.md", content)
        self.assertTrue(any("exactly one" in item for item in errors))

    def test_rejects_spdx_strings_outside_a_comment(self) -> None:
        content = "SPDX-FileCopyrightText: 2026 Example Author\nSPDX-License-Identifier: GPL-3.0-only\n"
        errors = spdx_header_errors("sample.md", content)
        self.assertTrue(any("HTML comment" in item for item in errors))

    def test_ignores_notices_outside_opening_area(self) -> None:
        content = "# Sample\n" + ("ordinary text\n" * 15) + VALID_HEADER
        errors = spdx_header_errors("sample.md", content)
        self.assertTrue(any("must start with an HTML comment" in item for item in errors))


class MarkdownLinkTests(unittest.TestCase):
    def test_accepts_existing_relative_link(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "docs").mkdir()
            (root / "README.md").write_text("[Guide](docs/guide.md)\n", encoding="utf-8")
            (root / "docs/guide.md").write_text("# Guide\n", encoding="utf-8")
            self.assertEqual(markdown_link_errors(root, "README.md", "[Guide](docs/guide.md)\n"), [])

    def test_rejects_missing_relative_link(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "README.md").write_text("[Missing](missing.md)\n", encoding="utf-8")
            errors = markdown_link_errors(root, "README.md", "[Missing](missing.md)\n")
            self.assertTrue(any("missing local link target" in item for item in errors))

    def test_ignores_links_inside_fenced_code(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            content = "```md\n[Missing](missing.md)\n```\n"
            (root / "README.md").write_text(content, encoding="utf-8")
            self.assertEqual(markdown_link_errors(root, "README.md", content), [])


class ProvenanceTests(unittest.TestCase):
    def test_hash_is_sha256(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "sample.txt"
            path.write_bytes(b"Lanternpath\n")
            self.assertEqual(sha256_file(path), hashlib.sha256(b"Lanternpath\n").hexdigest())

    def test_updater_refuses_unregistered_files(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            subprocess.run(["git", "init", "-q", str(root)], check=True)
            (root / "PROVENANCE.toml").write_text(
                "[meta]\nschema_version=1\nalgorithm=\"SHA-256\"\n[[files]]\npath=\"known.txt\"\nclassification=\"project-original\"\nsha256=\"\"\n",
                encoding="utf-8",
            )
            (root / "known.txt").write_text("known\n", encoding="utf-8")
            (root / "unregistered.txt").write_text("unknown\n", encoding="utf-8")
            errors = update_provenance(root)
            self.assertTrue(any("add explicit provenance entries" in item for item in errors))

    def test_updater_refreshes_registered_digest(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            subprocess.run(["git", "init", "-q", str(root)], check=True)
            (root / "known.txt").write_text("known\n", encoding="utf-8")
            (root / "PROVENANCE.toml").write_text(
                "[meta]\nschema_version=1\nalgorithm=\"SHA-256\"\n[[files]]\npath=\"known.txt\"\nclassification=\"project-original\"\nsha256=\"\"\n",
                encoding="utf-8",
            )
            self.assertEqual(update_provenance(root), [])
            self.assertIn(hashlib.sha256(b"known\n").hexdigest(), (root / "PROVENANCE.toml").read_text(encoding="utf-8"))

    def test_git_inventory_includes_untracked_nonignored_files(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            subprocess.run(["git", "init", "-q", str(root)], check=True)
            (root / "tracked.txt").write_text("a", encoding="utf-8")
            subprocess.run(["git", "-C", str(root), "add", "tracked.txt"], check=True)
            (root / "untracked.txt").write_text("b", encoding="utf-8")
            (root / ".gitignore").write_text("ignored.txt\n", encoding="utf-8")
            (root / "ignored.txt").write_text("c", encoding="utf-8")
            paths = git_inventory(root)
            self.assertIn("tracked.txt", paths)
            self.assertIn("untracked.txt", paths)
            self.assertNotIn("ignored.txt", paths)


if __name__ == "__main__":
    unittest.main()
