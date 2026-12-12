#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Deatrid
# SPDX-License-Identifier: GPL-3.0-only
"""Validate Lanternpath's repository inventory, SPDX notices, provenance, and links."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit

PROJECT_LICENSE = "GPL-3.0-only"
SUPPORTED_SUFFIXES = {".md", ".py", ".toml", ".yml", ".yaml", ".txt"}
SUPPORTED_NAMES = {".editorconfig", ".gitattributes", ".gitignore"}
REQUIRED_FILES = {
    ".editorconfig",
    ".gitattributes",
    ".gitignore",
    ".github/workflows/project-validation.yml",
    "LICENSE",
    "README.md",
    "README.en-US.md",
    "docs/README.ru.md",
    "docs/README.en-US.md",
    "SPDX_POLICY.toml",
    "PROVENANCE.toml",
    "scripts/check_project.py",
    "tests/test_check_project.py",
}
HEADER_LINES = 12
PNG_SIGNATURE = bytes.fromhex("89504e470d0a1a0a")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def git_inventory(root: Path) -> list[str]:
    """Return tracked plus non-ignored untracked repository files."""
    result = subprocess.run(
        ["git", "-C", str(root), "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return sorted({item.decode("utf-8") for item in result.stdout.split(b"\0") if item})


def parse_toml(path: Path) -> dict:
    return tomllib.loads(path.read_text(encoding="utf-8"))


def media_sidecar_errors(root: Path, relative_path: str, text: str) -> list[str]:
    """Validate the exact TOML sidecar for a project-authored PNG asset."""
    if not relative_path.endswith(".png.license.toml"):
        return [f"{relative_path}: media sidecars must use the exact .png.license.toml suffix"]
    asset_relative = relative_path[:-len(".license.toml")]
    asset_path = root / asset_relative
    if not asset_path.is_file() or asset_path.is_symlink():
        return [f"{relative_path}: referenced PNG asset is missing or not a regular file"]
    errors: list[str] = []
    try:
        metadata = tomllib.loads(text)
        data = asset_path.read_bytes()
    except (OSError, tomllib.TOMLDecodeError) as exc:
        return [f"{relative_path}: cannot read media sidecar or asset: {exc}"]
    if not data.startswith(PNG_SIGNATURE):
        errors.append(f"{asset_relative}: invalid PNG signature")
    expected = {
        "asset": asset_relative,
        "media_type": "image/png",
        "classification": "project-original",
        "origin": "created-for-project",
        "license": PROJECT_LICENSE,
    }
    for key, value in expected.items():
        if metadata.get(key) != value:
            errors.append(f"{relative_path}: {key} must be {value!r}")
    copyright = metadata.get("copyright")
    if not isinstance(copyright, list) or not any(str(item).strip() for item in copyright):
        errors.append(f"{relative_path}: copyright must contain a non-empty rights-holder record")
    if not isinstance(metadata.get("purpose"), str) or not metadata["purpose"].strip():
        errors.append(f"{relative_path}: purpose must be a non-empty string")
    if metadata.get("sha256") != sha256_bytes(data):
        errors.append(f"{relative_path}: SHA-256 does not match {asset_relative}")
    return errors


def spdx_header_errors(relative_path: str, text: str) -> list[str]:
    """Require SPDX notices in a genuine opening comment, not arbitrary file text."""
    lines = text.splitlines()
    errors: list[str] = []
    suffix = Path(relative_path).suffix.lower()

    if suffix == ".md":
        if not lines or lines[0].strip() != "<!--":
            errors.append(f"{relative_path}: Markdown SPDX header must start with an HTML comment")
            opening = ""
        else:
            closing = next((i for i, line in enumerate(lines[:HEADER_LINES]) if "-->" in line), None)
            if closing is None:
                errors.append(f"{relative_path}: opening SPDX HTML comment is not closed in the header")
                opening = "\n".join(lines[:HEADER_LINES])
            else:
                opening = "\n".join(lines[:closing + 1])
    else:
        comment_lines = []
        for index, line in enumerate(lines[:HEADER_LINES]):
            stripped = line.strip()
            if index == 0 and stripped.startswith("#!"):
                comment_lines.append(line)
                continue
            if not stripped or stripped.startswith("#"):
                comment_lines.append(line)
                continue
            break
        opening = "\n".join(comment_lines)

    copyright_lines = re.findall(r"SPDX-FileCopyrightText:\s*(.+?)\s*$", opening, re.MULTILINE)
    opening_license_lines = re.findall(r"SPDX-License-Identifier:\s*(.+?)\s*$", opening, re.MULTILINE)

    if not copyright_lines or not any(value.strip() for value in copyright_lines):
        errors.append(f"{relative_path}: missing SPDX-FileCopyrightText in the opening comment")
    if len(opening_license_lines) != 1:
        errors.append(f"{relative_path}: expected exactly one SPDX-License-Identifier in the opening comment")
    elif opening_license_lines[0].strip() != PROJECT_LICENSE:
        errors.append(
            f"{relative_path}: expected {PROJECT_LICENSE}, found {opening_license_lines[0].strip()}"
        )
    return errors


def markdown_link_errors(root: Path, relative_path: str, text: str) -> list[str]:
    """Check relative Markdown destinations and reject paths escaping the repository."""
    errors: list[str] = []
    in_fence = False
    link_pattern = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
    source = root / relative_path
    for line_number, line in enumerate(text.splitlines(), 1):
        stripped = line.lstrip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for match in link_pattern.finditer(line):
            raw_target = match.group(1).strip().split(maxsplit=1)[0].strip("<>")
            parsed = urlsplit(raw_target)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            target_path = Path(unquote(parsed.path))
            resolved = (source.parent / target_path).resolve()
            try:
                resolved.relative_to(root.resolve())
            except ValueError:
                errors.append(
                    f"{relative_path}:{line_number}: relative link escapes repository: {raw_target}"
                )
                continue
            if not resolved.exists():
                errors.append(
                    f"{relative_path}:{line_number}: missing local link target: {raw_target}"
                )
    return errors


def language_pair_errors(root: Path, inventory: list[str]) -> list[str]:
    """Require explicit Russian/en-US pairs and reject ambiguous legacy English names."""
    paths = set(inventory)
    errors: list[str] = []

    if "README.en.md" in paths:
        errors.append("README.en.md: use README.en-US.md for the English (US) home page")
    if "README.md" not in paths:
        errors.append("README.md: missing primary Russian home page")
    if "README.en-US.md" not in paths:
        errors.append("README.md: missing README.en-US.md English (US) language pair")

    required_indexes = {"docs/README.ru.md", "docs/README.en-US.md"}
    for required in sorted(required_indexes - paths):
        errors.append(f"missing localized documentation index: {required}")

    for path in sorted(paths):
        if not path.startswith("docs/") or not path.endswith(".md"):
            continue
        if path.endswith(".en.md"):
            errors.append(f"{path}: use the explicit .en-US.md locale suffix")
        elif path.endswith(".ru.md"):
            peer = path[:-6] + ".en-US.md"
            if peer not in paths:
                errors.append(f"{path}: missing English (US) pair {peer}")
        elif path.endswith(".en-US.md"):
            peer = path[:-9] + ".ru.md"
            if peer not in paths:
                errors.append(f"{path}: missing Russian pair {peer}")
        else:
            errors.append(f"{path}: documentation Markdown pages must declare .ru.md or .en-US.md")
    return errors


def localization_page_errors(relative_path: str, text: str) -> list[str]:
    """Require page language/type metadata and same-locale page navigation."""
    errors: list[str] = []
    if relative_path == "README.md":
        language = "ru"
        counterpart = "README.en-US.md"
        home = "README.md"
        docs_index = "docs/README.ru.md"
    elif relative_path == "README.en-US.md":
        language = "en-US"
        counterpart = "README.md"
        home = "README.en-US.md"
        docs_index = "docs/README.en-US.md"
    elif relative_path.startswith("docs/") and relative_path.endswith(".ru.md"):
        language = "ru"
        counterpart = PurePosixPath(relative_path).name[:-6] + ".en-US.md"
        home = "../README.md"
        docs_index = "README.ru.md"
    elif relative_path.startswith("docs/") and relative_path.endswith(".en-US.md"):
        language = "en-US"
        counterpart = PurePosixPath(relative_path).name[:-9] + ".ru.md"
        home = "../README.en-US.md"
        docs_index = "README.en-US.md"
    else:
        return errors

    if language == "ru":
        if not re.search(r"\*\*Язык страницы:\*\*\s*Русский \(основной\)", text):
            errors.append(f"{relative_path}: missing primary Russian page-language declaration")
        if not re.search(r"\*\*Тип страницы:\*\*\s*\S+", text):
            errors.append(f"{relative_path}: missing page-type declaration")
        if not re.search(r"\*\*(?:Навигация|Разделы):\*\*", text):
            errors.append(f"{relative_path}: missing Russian navigation block")
    else:
        if not re.search(r"\*\*Page language:\*\*\s*English \(US\)", text):
            errors.append(f"{relative_path}: missing English (US) page-language declaration")
        if not re.search(r"\*\*Page type:\*\*\s*\S+", text):
            errors.append(f"{relative_path}: missing page-type declaration")
        if not re.search(r"\*\*Navigation:\*\*", text):
            errors.append(f"{relative_path}: missing English navigation block")

    for target, purpose in (
        (counterpart, "language-pair switch"),
        (home, "same-locale home-page navigation"),
        (docs_index, "same-locale documentation navigation"),
    ):
        if not re.search(r"\]\(" + re.escape(target) + r"(?:#[^)]+)?\)", text):
            errors.append(f"{relative_path}: missing {purpose} link to {target}")
    return errors


def documentation_index_errors(relative_path: str, text: str) -> list[str]:
    """Prevent a localized documentation index from listing pages in the other locale."""
    if relative_path == "docs/README.ru.md":
        locale = "ru"
        allowed_counterpart = "README.en-US.md"
        required_groups = (
            "## Основополагающие документы и политики",
            "## Продукт и модель содержания",
            "## Структура и качество",
            "## История решений и источники",
        )
    elif relative_path == "docs/README.en-US.md":
        locale = "en-US"
        allowed_counterpart = "README.ru.md"
        required_groups = (
            "## Foundational documents and policies",
            "## Product and content model",
            "## Structure and quality",
            "## Decision history and references",
        )
    else:
        return []

    errors: list[str] = []
    for heading in required_groups:
        if heading not in text:
            errors.append(f"{relative_path}: missing page-type group {heading!r}")
    in_fence = False
    link_pattern = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
    source = Path(relative_path)
    for line_number, line in enumerate(text.splitlines(), 1):
        stripped = line.lstrip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for match in link_pattern.finditer(line):
            raw_target = match.group(1).strip().split(maxsplit=1)[0].strip("<>")
            parsed = urlsplit(raw_target)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            resolved = (source.parent / unquote(parsed.path)).as_posix()
            if not resolved.startswith("docs/") or not resolved.endswith(".md"):
                continue
            if resolved == f"docs/{allowed_counterpart}":
                continue
            if locale == "ru" and resolved.endswith(".en-US.md"):
                errors.append(
                    f"{relative_path}:{line_number}: Russian index must not list English (US) page {raw_target}"
                )
            elif locale == "en-US" and resolved.endswith(".ru.md"):
                errors.append(
                    f"{relative_path}:{line_number}: English (US) index must not list Russian page {raw_target}"
                )
    return errors


def render_manifest(meta: dict, entries: list[dict]) -> str:
    lines = [
        "# SPDX-FileCopyrightText: 2026 Deatrid",
        "# SPDX-License-Identifier: GPL-3.0-only",
        "# Per-file provenance and SHA-256 inventory.",
        "# PROVENANCE.toml is excluded from its own digest list to avoid recursive hashing.",
        "",
        "[meta]",
        f"schema_version = {int(meta.get('schema_version', 1))}",
        f"algorithm = {json.dumps(meta.get('algorithm', 'SHA-256'))}",
        f"self_integrity = {json.dumps(meta.get('self_integrity', 'Anchored by the Git blob and containing commit; self-hashing is excluded.'))}",
        "",
    ]
    for entry in sorted(entries, key=lambda item: item["path"]):
        lines.extend(["[[files]]", f"path = {json.dumps(entry['path'])}"])
        for key in ("classification", "origin", "license", "source", "rights_holder", "reason"):
            if key in entry:
                lines.append(f"{key} = {json.dumps(entry[key], ensure_ascii=False)}")
        if "copyright" in entry:
            lines.append(
                "copyright = [" + ", ".join(json.dumps(x, ensure_ascii=False) for x in entry["copyright"]) + "]"
            )
        lines.append(f"sha256 = {json.dumps(entry.get('sha256', ''))}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def update_provenance(root: Path) -> list[str]:
    """Refresh hashes for already classified files; never invent metadata for new files."""
    errors: list[str] = []
    manifest_path = root / "PROVENANCE.toml"
    if not manifest_path.is_file():
        return ["PROVENANCE.toml is missing"]
    try:
        manifest = parse_toml(manifest_path)
        inventory = set(git_inventory(root)) - {"PROVENANCE.toml"}
    except (OSError, subprocess.CalledProcessError, tomllib.TOMLDecodeError) as exc:
        return [f"cannot read repository inventory or provenance: {exc}"]
    entries = manifest.get("files", [])
    entry_paths = [entry.get("path", "") for entry in entries]
    if len(entry_paths) != len(set(entry_paths)):
        errors.append("PROVENANCE.toml contains duplicate file paths")
    known = set(entry_paths)
    missing = sorted(inventory - known)
    stale = sorted(known - inventory)
    if missing:
        errors.append("add explicit provenance entries before updating hashes: " + ", ".join(missing))
    if stale:
        errors.append("remove stale provenance entries before updating hashes: " + ", ".join(stale))
    if errors:
        return errors
    updated = []
    for entry in entries:
        record = dict(entry)
        file_path = root / record["path"]
        if file_path.is_symlink() or not file_path.is_file():
            errors.append(f"{record['path']}: expected a regular non-symlink file")
            continue
        record["sha256"] = sha256_file(file_path)
        updated.append(record)
    if errors:
        return errors
    manifest_path.write_text(render_manifest(manifest.get("meta", {}), updated), encoding="utf-8", newline="\n")
    return []


def validate_project(root: Path) -> list[str]:
    errors: list[str] = []
    try:
        inventory = git_inventory(root)
    except (OSError, subprocess.CalledProcessError) as exc:
        return [f"cannot inspect Git inventory: {exc}"]

    inventory_set = set(inventory)
    for required in sorted(REQUIRED_FILES):
        if required not in inventory_set:
            errors.append(f"missing required file: {required}")

    for relative_path in inventory:
        path = root / relative_path
        if path.is_symlink():
            errors.append(f"{relative_path}: symlinks are not accepted in the initial foundation")
            continue
        if not path.is_file():
            errors.append(f"{relative_path}: expected a regular file")
            continue
        if relative_path == "PROVENANCE.toml":
            try:
                errors.extend(spdx_header_errors(relative_path, path.read_text(encoding="utf-8")))
            except (UnicodeDecodeError, OSError) as exc:
                errors.append(f"{relative_path}: cannot read UTF-8 text: {exc}")
            continue
        if relative_path == "LICENSE":
            continue
        if path.suffix.lower() == ".png":
            sidecar = f"{relative_path}.license.toml"
            if sidecar not in inventory_set:
                errors.append(f"{relative_path}: missing exact media sidecar {sidecar}")
            try:
                if not path.read_bytes().startswith(PNG_SIGNATURE):
                    errors.append(f"{relative_path}: invalid PNG signature")
            except OSError as exc:
                errors.append(f"{relative_path}: cannot read binary media: {exc}")
            continue
        if path.suffix.lower() not in SUPPORTED_SUFFIXES and path.name not in SUPPORTED_NAMES:
            errors.append(f"{relative_path}: unsupported file format; define a reviewed sidecar policy first")
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError) as exc:
            errors.append(f"{relative_path}: cannot read UTF-8 text: {exc}")
            continue
        errors.extend(spdx_header_errors(relative_path, text))
        if relative_path.endswith(".png.license.toml"):
            errors.extend(media_sidecar_errors(root, relative_path, text))
        if path.suffix.lower() == ".md":
            errors.extend(markdown_link_errors(root, relative_path, text))
            errors.extend(localization_page_errors(relative_path, text))
            errors.extend(documentation_index_errors(relative_path, text))

    errors.extend(language_pair_errors(root, inventory))

    policy_path = root / "SPDX_POLICY.toml"
    manifest_path = root / "PROVENANCE.toml"
    if policy_path.is_file() and manifest_path.is_file():
        try:
            policy = parse_toml(policy_path)
            manifest = parse_toml(manifest_path)
            project_policy = policy.get("policy", {})
            if project_policy.get("project_license") != PROJECT_LICENSE:
                errors.append(f"SPDX_POLICY.toml: project_license must be {PROJECT_LICENSE}")
            if project_policy.get("license_file") != "LICENSE":
                errors.append("SPDX_POLICY.toml: license_file must be LICENSE")
            license_exception = policy.get("files", {}).get("LICENSE", {})
            if license_exception.get("classification") != "license-text":
                errors.append("SPDX_POLICY.toml: LICENSE must be classified as license-text")
            if set(policy.get("files", {})) != {"LICENSE"}:
                errors.append("SPDX_POLICY.toml: only the exact LICENSE path is excepted in the initial foundation")
            media_policy = policy.get("media_policy", {})
            if media_policy.get("supported_formats") != ["image/png"]:
                errors.append("SPDX_POLICY.toml: media_policy.supported_formats must contain only image/png")
            if media_policy.get("sidecar_suffix") != ".license.toml":
                errors.append("SPDX_POLICY.toml: media_policy.sidecar_suffix must be .license.toml")
            expected_license_hash = project_policy.get("license_sha256", "")
            actual_license_hash = sha256_file(root / "LICENSE") if (root / "LICENSE").is_file() else ""
            if not expected_license_hash or expected_license_hash == "PENDING":
                errors.append("SPDX_POLICY.toml: license_sha256 has not been pinned")
            elif actual_license_hash != expected_license_hash:
                errors.append("LICENSE: SHA-256 differs from the pinned standard text")

            meta = manifest.get("meta", {})
            if meta.get("algorithm") != "SHA-256":
                errors.append("PROVENANCE.toml: meta.algorithm must be SHA-256")
            entries = manifest.get("files", [])
            paths = [entry.get("path", "") for entry in entries]
            if len(paths) != len(set(paths)):
                errors.append("PROVENANCE.toml: duplicate file paths")
            expected_paths = inventory_set - {"PROVENANCE.toml"}
            registered_paths = set(paths)
            for missing in sorted(expected_paths - registered_paths):
                errors.append(f"PROVENANCE.toml: missing file entry: {missing}")
            for stale in sorted(registered_paths - expected_paths):
                errors.append(f"PROVENANCE.toml: stale file entry: {stale}")

            for entry in entries:
                rel = entry.get("path", "")
                if not rel or PurePosixPath(rel).is_absolute() or ".." in PurePosixPath(rel).parts:
                    errors.append(f"PROVENANCE.toml: unsafe path: {rel!r}")
                    continue
                target = root / rel
                if not target.is_file() or target.is_symlink():
                    errors.append(f"PROVENANCE.toml: {rel} is not a regular file")
                    continue
                if entry.get("sha256") != sha256_file(target):
                    errors.append(f"PROVENANCE.toml: SHA-256 mismatch: {rel}")
                classification = entry.get("classification")
                if rel == "LICENSE":
                    if classification != "license-text":
                        errors.append("PROVENANCE.toml: LICENSE must be license-text")
                    if entry.get("source") != "https://www.gnu.org/licenses/gpl-3.0.txt":
                        errors.append("PROVENANCE.toml: LICENSE source must point to the official GNU text")
                else:
                    if classification != "project-original":
                        errors.append(f"PROVENANCE.toml: unexpected initial classification for {rel}")
                    if entry.get("license") != PROJECT_LICENSE:
                        errors.append(f"PROVENANCE.toml: {rel} must declare {PROJECT_LICENSE}")
                    if not entry.get("copyright"):
                        errors.append(f"PROVENANCE.toml: {rel} has no copyright record")
                    if entry.get("origin") != "created-for-project":
                        errors.append(f"PROVENANCE.toml: {rel} has an unexpected origin")
        except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError, KeyError) as exc:
            errors.append(f"cannot validate policy or provenance TOML: {exc}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate the Lanternpath repository foundation.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument(
        "--update-provenance",
        action="store_true",
        help="refresh hashes for existing, explicitly registered files only",
    )
    args = parser.parse_args()
    root = args.root.resolve()
    if args.update_provenance:
        errors = update_provenance(root)
        if errors:
            for error in errors:
                print(f"ERROR: {error}", file=sys.stderr)
            return 1
        print("Updated SHA-256 values for explicitly registered files.")
        return 0

    errors = validate_project(root)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        print(f"Validation failed with {len(errors)} error(s).", file=sys.stderr)
        return 1
    print("Lanternpath repository validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
