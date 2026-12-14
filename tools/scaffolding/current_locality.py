#!/usr/bin/env python3
"""Prepare/check current PKG/DEL localities without authoring commitments.

The shell entrypoints select this route with --current. Python 3 and PyYAML
are required.
"""
from __future__ import annotations

import argparse
from contextlib import contextmanager
import os
from pathlib import Path
import re
import stat
import sys
import uuid

try:
    import yaml
except ModuleNotFoundError:
    if __name__ != "__main__":
        raise
    print("FAIL: PyYAML unavailable. Set PYTHON to an interpreter with PyYAML.", file=sys.stderr)
    raise SystemExit(1 if sys.argv[1:2] == ["check"] else 2)

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools.deliverables.cli import Invalid, parse
from tools.scope_of_work.common import DELIVERABLE_ID, PACKAGE_ID, SCHEMA, SowError, parse_frontmatter


@contextmanager
def directory(path, *, parent=None, create=False):
    """Open each locality component relative to its already inspected parent."""
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    name = path if parent is None else path.name
    try:
        fd = os.open(name, flags, dir_fd=parent)
    except FileNotFoundError:
        if not create:
            raise
        try:
            os.mkdir(name, dir_fd=parent)
        except FileExistsError:
            pass  # A concurrent preparer may have won. Inspect its result too.
        else:
            print(f"CREATED_PATH: {path}")
        fd = os.open(name, flags, dir_fd=parent)
    try:
        yield fd
    finally:
        os.close(fd)


@contextmanager
def locality(target, *, create=False):
    package = target.parent
    with directory(package.parent) as root, directory(package, parent=root) as parent:
        with directory(target, parent=parent, create=create) as folder:
            yield folder


def read_regular(parent, name, *, required=False):
    try:
        fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=parent)
    except FileNotFoundError:
        if required:
            raise Invalid(f"missing {name}")
        return None
    if not stat.S_ISREG(os.fstat(fd).st_mode):
        os.close(fd)
        raise Invalid(f"{name} must be a regular file")
    with os.fdopen(fd, "r", encoding="utf-8") as stream:
        return stream.read()


def inspect_identity(parent, identity, package, *, required=False, authored=False):
    declaration = read_regular(parent, "deliverable.yaml", required=required)
    if declaration is not None:
        data = parse(declaration, "deliverable.yaml", expected_id=identity)
        if not data.get("name", "").strip():
            raise Invalid("deliverable.yaml must include a nonempty name for a current locality")
    scope = read_regular(parent, "ScopeOfWork.md", required=authored)
    if scope is not None:
        try:
            fields, _ = parse_frontmatter(scope)
        except SowError as exc:
            raise Invalid(f"ScopeOfWork.md: {exc}") from exc
        expected = {"schema": SCHEMA, "deliverable_id": identity, "package_id": package}
        for key, value in expected.items():
            if fields.get(key) != value:
                raise Invalid(f"ScopeOfWork.md {key} must equal {value}")
    return declaration is not None


def write_declaration(parent, identity, label, display):
    data = yaml.safe_dump({"id": identity, "name": label, "needs": []}, sort_keys=False)
    temporary = ".deliverable-" + uuid.uuid4().hex
    fd = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW,
                 0o666, dir_fd=parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as stream:
            stream.write(data)
        try:
            # Publish complete bytes without replacing a concurrent or older file.
            os.link(temporary, "deliverable.yaml", src_dir_fd=parent,
                    dst_dir_fd=parent, follow_symlinks=False)
        except FileExistsError:
            return
        print(f"CREATED_PATH: {display / 'deliverable.yaml'}")
    finally:
        os.unlink(temporary, dir_fd=parent)


def native_identity(value):
    identity, separator, suffix = value.partition("_")
    match = DELIVERABLE_ID.fullmatch(identity)
    if not match or (separator and not re.fullmatch(r"[^/\\\r\n]+", suffix)):
        raise Invalid("expected a DEL identity with two or three digits per part and optional _description")
    return identity, "PKG-" + match.group(1)


def prepare_package(args):
    if not PACKAGE_ID.fullmatch(args.identity):
        raise Invalid("current package identity must be PKG- followed by two or three digits")
    target = args.parent.absolute() / args.identity
    with directory(target.parent) as parent, directory(target, parent=parent, create=True):
        pass
    print(f"Package: {target}")


def prepare_deliverable(args):
    identity, package = native_identity(args.identity)
    root = args.parent.absolute()
    if root.name != package:
        raise Invalid("deliverable package identity disagrees with supplied package folder")
    target = root / identity
    with locality(target, create=True) as folder:
        if not inspect_identity(folder, identity, package):
            write_declaration(folder, identity, args.label, target)
            inspect_identity(folder, identity, package, required=True)
    print(f"Prepared: {target}; ScopeOfWork authoring remains separate")


def check(args):
    target = args.target.absolute()
    identity, package = native_identity(target.name)
    if target.name != identity or target.parent.name != package:
        raise Invalid("expected a current PKG-nn/DEL-nn-nn locality")
    if args.accepted is not None and native_identity(args.accepted)[0] != identity:
        raise Invalid("accepted deliverable identity disagrees with the locality")
    with locality(target) as folder:
        inspect_identity(folder, identity, package, required=True, authored=not args.prepared)
    stage = "prepared" if args.prepared else "authored"
    print(f"PASS: {identity} — {stage} locality structure/identity; no acceptance claim")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for command in ("package", "deliverable"):
        sub = commands.add_parser(command)
        sub.add_argument("parent", type=Path)
        sub.add_argument("identity")
        sub.add_argument("label")
    sub = commands.add_parser("check")
    sub.add_argument("target", type=Path)
    sub.add_argument("accepted", nargs="?")
    sub.add_argument("--prepared", action="store_true",
                     help="check structural preparation before ScopeOfWork authoring")
    args = parser.parse_args()
    try:
        if args.command != "check" and not args.label.strip():
            raise Invalid("the accepted name must be nonempty")
        {"package": prepare_package, "deliverable": prepare_deliverable, "check": check}[args.command](args)
    except (Invalid, OSError, ValueError, yaml.YAMLError, RecursionError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1 if args.command == "check" else 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
