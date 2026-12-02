#!/usr/bin/env python3
"""Validate every skill manifest in this repository against FORMAT.md (schema 1).

Exits non-zero and prints every violation if any skill is invalid.
Run: pip install pyyaml && python3 scripts/validate_skills.py
"""

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
INFRA_DIRS = {".github", "scripts"}

SEMVER = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(?:-[\w.-]+)?(?:\+[\w.-]+)?$")
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
CONSTRAINT = re.compile(r"^(>=|<=|>|<|=|\^|~)?\d+(\.\d+){0,2}$")
SHELL_LEVELS = {"none", "restricted", "full"}
URL_PATTERN = re.compile(r"^(https?)://([^/*]+)/(\S*)$")

errors: list = []


def fail(skill: str, msg: str) -> None:
    errors.append(f"{skill}: {msg}")


def check_path_inside(skill_dir: Path, rel: str) -> Path:
    p = (skill_dir / rel).resolve()
    if not p.is_relative_to(skill_dir.resolve()):
        raise ValueError("escapes skill directory")
    return p


def valid_network_pattern(pattern: str) -> bool:
    return bool(URL_PATTERN.match(pattern))


def validate_skill(skill_dir: Path) -> None:
    skill = skill_dir.name
    manifest_path = skill_dir / "skill.yml"
    try:
        raw = manifest_path.read_text(encoding="utf-8")
    except FileNotFoundError:
        fail(skill, "skill.yml missing")
        return
    try:
        manifest = yaml.safe_load(raw)
    except yaml.YAMLError as exc:
        fail(skill, f"invalid YAML: {exc}")
        return

    if not isinstance(manifest, dict):
        fail(skill, "manifest is not a mapping")
        return

    if manifest.get("schema") != 1:
        fail(skill, f"unsupported schema {manifest.get('schema')!r}")

    ident = manifest.get("id")
    if not isinstance(ident, str) or ident != skill or not SLUG.match(ident):
        fail(skill, "id missing, invalid, or does not match the directory name")

    for field in ("name", "description", "author", "license"):
        value = manifest.get(field)
        if not isinstance(value, str) or not value.strip():
            fail(skill, f"field {field!r} is missing or not a non-empty string")

    version = manifest.get("version")
    if not isinstance(version, str) or not SEMVER.match(version):
        fail(skill, f"version {version!r} is not a valid SemVer string")

    tags = manifest.get("tags", [])
    if tags is not None and (
        not isinstance(tags, list) or not all(isinstance(t, str) for t in tags)
    ):
        fail(skill, "tags must be a list of strings")

    instructions = manifest.get("instructions")
    if not isinstance(instructions, dict) or not isinstance(instructions.get("default"), str):
        fail(skill, "instructions.default is missing or not a string")
        instructions = instructions if isinstance(instructions, dict) else {}
    else:
        try:
            p = check_path_inside(skill_dir, instructions["default"])
            if not p.is_file():
                fail(skill, f"instruction file {instructions['default']!r} does not exist")
        except (ValueError, OSError):
            fail(skill, f"instructions.default {instructions['default']!r} escapes the skill directory")

    for i, variant in enumerate(instructions.get("variants", []) or []):
        if not isinstance(variant, dict):
            fail(skill, f"variant {i} is not a mapping")
            continue
        models = variant.get("models")
        if (
            not isinstance(models, list)
            or not models
            or not all(isinstance(m, str) for m in models)
        ):
            fail(skill, f"variant {i} needs a non-empty models list of strings")
        file = variant.get("file")
        if not isinstance(file, str):
            fail(skill, f"variant {i} needs a file")
            continue
        try:
            p = check_path_inside(skill_dir, file)
            if not p.is_file():
                fail(skill, f"variant {i} file {file!r} does not exist")
        except (ValueError, OSError):
            fail(skill, f"variant {i} file {file!r} escapes the skill directory")

    permissions = manifest.get("permissions")
    if not isinstance(permissions, dict):
        fail(skill, "permissions section is missing")
    else:
        if permissions.get("shell") not in SHELL_LEVELS:
            fail(skill, "permissions.shell must be one of none, restricted, full")
        for key in ("network", "mcp"):
            entries = permissions.get(key)
            if not isinstance(entries, list) or not all(
                isinstance(e, str) for e in entries
            ):
                fail(skill, f"permissions.{key} must be a list of strings")
            elif key == "network":
                for e in entries:
                    if not valid_network_pattern(e):
                        fail(skill, f"network entry {e!r} is not a valid URL pattern")

    secrets = manifest.get("secrets", [])
    if not isinstance(secrets, list):
        fail(skill, "secrets must be a list")
    else:
        seen = set()
        for i, secret in enumerate(secrets):
            if not isinstance(secret, dict):
                fail(skill, f"secret {i} is not a mapping")
                continue
            name = secret.get("name")
            if not isinstance(name, str) or not SLUG.match(name):
                fail(skill, f"secret {i} name {name!r} is not a valid slug")
            elif name in seen:
                fail(skill, f"secret name {name!r} is duplicated")
            else:
                seen.add(name)
            for field in ("label", "description"):
                value = secret.get(field)
                if not isinstance(value, str) or not value.strip():
                    fail(skill, f"secret {i} field {field!r} is missing or empty")
            if not isinstance(secret.get("required"), bool):
                fail(skill, f"secret {i} field required must be a boolean")

    requirements = manifest.get("requirements")
    if not isinstance(requirements, dict):
        fail(skill, "requirements section is missing")
    else:
        constraint = requirements.get("euronyxi")
        if (
            not isinstance(constraint, str)
            or not CONSTRAINT.match(constraint.replace(" ", ""))
        ):
            fail(skill, f"requirements.euronyxi {constraint!r} is not a valid version constraint")
        services = requirements.get("services", [])
        if not isinstance(services, list) or not all(
            isinstance(s, str) for s in services
        ):
            fail(skill, "requirements.services must be a list of strings")

    if not (skill_dir / "README.md").is_file():
        fail(skill, "README.md is missing")


def main() -> int:
    skill_dirs = sorted(
        p
        for p in ROOT.iterdir()
        if p.is_dir() and not p.name.startswith(".") and p.name not in INFRA_DIRS
    )
    if not skill_dirs:
        print("FAIL: no skills found")
        return 1
    for d in skill_dirs:
        validate_skill(d)
    if errors:
        print(f"FAIL: {len(errors)} violation(s)")
        for e in errors:
            print("  -", e)
        return 1
    print(f"OK: {len(skill_dirs)} skill(s) valid against FORMAT.md (schema 1)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
