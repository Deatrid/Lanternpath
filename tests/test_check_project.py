#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Deatrid
# SPDX-License-Identifier: GPL-3.0-only
"""Unit tests for the repository validation helpers."""

from __future__ import annotations

import hashlib
import subprocess
import tempfile
import unittest
import struct
import zlib
from pathlib import Path

from scripts.check_project import (
    git_inventory,
    language_pair_errors,
    localization_page_errors,
    documentation_index_errors,
    markdown_link_errors,
    media_sidecar_errors,
    png_format_errors,
    sha256_file,
    spdx_header_errors,
    update_provenance,
)

VALID_HEADER = """<!--
SPDX-FileCopyrightText: 2026 Example Author
SPDX-License-Identifier: GPL-3.0-only
-->
"""

def valid_test_png() -> bytes:
    def chunk(kind: bytes, payload: bytes) -> bytes:
        crc = zlib.crc32(payload, zlib.crc32(kind)) & 0xffffffff
        return struct.pack(">I", len(payload)) + kind + payload + struct.pack(">I", crc)

    signature = bytes.fromhex("89504e470d0a1a0a")
    ihdr = struct.pack(">IIBBBBB", 1, 1, 8, 6, 0, 0, 0)
    scanline = b"\x00\x20\x40\x60\xff"
    return signature + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(scanline)) + chunk(b"IEND", b"")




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


class LocalizationPairTests(unittest.TestCase):
    def test_requires_english_us_home_page_and_localized_indexes(self) -> None:
        paths = ["README.md", "docs/README.ru.md", "docs/README.en-US.md"]
        errors = language_pair_errors(Path("."), paths)
        self.assertTrue(any("README.en-US.md" in item for item in errors))

    def test_requires_matching_en_us_document_pair(self) -> None:
        paths = [
            "README.md",
            "README.en-US.md",
            "docs/README.ru.md",
            "docs/README.en-US.md",
            "docs/POLICY.ru.md",
        ]
        errors = language_pair_errors(Path("."), paths)
        self.assertTrue(any("POLICY.en-US.md" in item for item in errors))

    def test_rejects_ambiguous_english_suffix(self) -> None:
        paths = [
            "README.md",
            "README.en-US.md",
            "docs/README.ru.md",
            "docs/README.en-US.md",
            "docs/POLICY.en.md",
        ]
        errors = language_pair_errors(Path("."), paths)
        self.assertTrue(any(".en-US.md locale suffix" in item for item in errors))


class LocalizationNavigationTests(unittest.TestCase):
    def test_accepts_russian_home_navigation(self) -> None:
        content = (
            "**Язык страницы:** Русский (основной)\n"
            "**Тип страницы:** Главная страница проекта\n"
            "**Навигация:** [Главная](README.md) · [Документация](docs/README.ru.md)\n"
            "[English (US)](README.en-US.md)\n"
        )
        self.assertEqual(localization_page_errors("README.md", content), [])

    def test_rejects_missing_english_locale_switch(self) -> None:
        content = (
            "**Page language:** English (US)\n"
            "**Page type:** Project home\n"
            "**Navigation:** [Home](README.en-US.md) · [Documentation](docs/README.en-US.md)\n"
        )
        errors = localization_page_errors("README.en-US.md", content)
        self.assertTrue(any("language-pair switch" in item for item in errors))

    def test_rejects_wrong_locale_in_documentation_index(self) -> None:
        content = (
            "# Russian documentation\n"
            "[Russian policy](POLICY.ru.md)\n"
            "[English policy](POLICY.en-US.md)\n"
            "[English index](README.en-US.md)\n"
        )
        errors = documentation_index_errors("docs/README.ru.md", content)
        self.assertTrue(any("must not list English (US) page" in item for item in errors))


    def test_rejects_documentation_index_without_page_type_groups(self) -> None:
        content = (
            "# Russian documentation\n"
            "## Only one group\n"
            "[Russian policy](POLICY.ru.md)\n"
            "[English index](README.en-US.md)\n"
        )
        errors = documentation_index_errors("docs/README.ru.md", content)
        self.assertTrue(any("missing page-type group" in item for item in errors))

    def test_accepts_language_switch_but_rejects_no_same_locale_links(self) -> None:
        content = (
            "# English documentation\n"
            "## Foundational documents and policies\n"
            "## Product and content model\n"
            "## Structure and quality\n"
            "## Decision history and references\n"
            "[Russian index](README.ru.md)\n"
            "[English policy](POLICY.en-US.md)\n"
        )
        errors = documentation_index_errors("docs/README.en-US.md", content)
        self.assertEqual(errors, [])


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


class LinkedImageMarkdownTests(unittest.TestCase):
    def test_checks_local_image_source_inside_linked_image(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "assets").mkdir()
            (root / "assets/button.png").write_bytes(b"image")
            (root / "README.md").write_text("# Home\n", encoding="utf-8")
            content = "[![English](assets/button.png)](README.md)\n"
            (root / "index.md").write_text(content, encoding="utf-8")
            self.assertEqual(markdown_link_errors(root, "index.md", content), [])

    def test_rejects_missing_destination_of_linked_image(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "assets").mkdir()
            (root / "assets/button.png").write_bytes(b"image")
            content = "[![English](assets/button.png)](missing-page.md)\n"
            (root / "index.md").write_text(content, encoding="utf-8")
            errors = markdown_link_errors(root, "index.md", content)
            self.assertTrue(any("missing local link target: missing-page.md" in item for item in errors))

    def test_rejects_missing_image_source_inside_linked_image(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            content = "[![English](assets/missing.png)](README.md)\n"
            (root / "index.md").write_text(content, encoding="utf-8")
            errors = markdown_link_errors(root, "index.md", content)
            self.assertTrue(any("missing local link target: assets/missing.png" in item for item in errors))


class MediaSidecarTests(unittest.TestCase):
    def _sidecar(self, asset: str, digest: str) -> str:
        return (
            "# SPDX-FileCopyrightText: 2026 Deatrid\n"
            "# SPDX-License-Identifier: GPL-3.0-only\n"
            f'asset = "{asset}"\n'
            'media_type = "image/png"\n'
            'classification = "project-original"\n'
            'origin = "created-for-project"\n'
            'license = "GPL-3.0-only"\n'
            'copyright = ["2026 Deatrid"]\n'
            'purpose = "Language selector segment."\n'
            f'sha256 = "{digest}"\n'
        )

    def test_accepts_png_with_matching_sidecar(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "assets").mkdir()
            data = valid_test_png()
            (root / "assets/button.png").write_bytes(data)
            digest = hashlib.sha256(data).hexdigest()
            content = self._sidecar("assets/button.png", digest)
            self.assertEqual(
                media_sidecar_errors(root, "assets/button.png.license.toml", content),
                [],
            )


    def test_rejects_signature_only_fake_png_even_with_matching_digest(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "assets").mkdir()
            data = bytes.fromhex("89504e470d0a1a0a") + b"minimal-test-payload"
            (root / "assets/button.png").write_bytes(data)
            digest = hashlib.sha256(data).hexdigest()
            content = self._sidecar("assets/button.png", digest)
            errors = media_sidecar_errors(root, "assets/button.png.license.toml", content)
            self.assertTrue(any("PNG" in item for item in errors))

    def test_png_validator_rejects_missing_iend(self) -> None:
        errors = png_format_errors(valid_test_png()[:-12], "button.png")
        self.assertTrue(any("missing terminal IEND" in item for item in errors))

    def test_png_validator_rejects_chunk_crc_mismatch(self) -> None:
        data = bytearray(valid_test_png())
        data[-13] ^= 0x01
        errors = png_format_errors(bytes(data), "button.png")
        self.assertTrue(any("CRC mismatch" in item for item in errors))

    def test_rejects_sidecar_with_wrong_asset_digest(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "assets").mkdir()
            data = valid_test_png()
            (root / "assets/button.png").write_bytes(data)
            content = self._sidecar("assets/button.png", "0" * 64)
            errors = media_sidecar_errors(root, "assets/button.png.license.toml", content)
            self.assertTrue(any("SHA-256 does not match" in item for item in errors))


class LinkedImageLocalizationTests(unittest.TestCase):
    def test_accepts_linked_image_as_language_pair_switch(self) -> None:
        content = (
            "**Page language:** English (US)\n"
            "**Page type:** Project home\n"
            "**Navigation:** [Home](README.en-US.md) · [Documentation](docs/README.en-US.md)\n"
            "[![Russian language button](assets/language-ru-inactive.png)](README.md)\n"
        )
        self.assertEqual(localization_page_errors("README.en-US.md", content), [])



if __name__ == "__main__":
    unittest.main()
