import os
from pathlib import Path
import subprocess
import sys

import pytest

HERE = Path(__file__).resolve().parent
HISTORICAL = HERE.parent / "validation/check_min_viable_fileset.sh"
FOUR_DOCUMENTS = HERE.parent / "validation/check_four_documents.sh"
KIT = ("Datasheet.md", "Specification.md", "Procedure.md", "Guidance.md")


def _historical_folder(root, identity="DEL-01-01"):
    folder = root / "1_Working" / f"{identity}_Test"
    folder.mkdir(parents=True)
    for name in ("_STATUS.md", "_CONTEXT.md", "_REFERENCES.md", "_SEMANTIC.md"):
        (folder / name).write_text("")
    if identity.startswith("DEL-"):
        number = identity.partition("_")[0]
        (folder / "deliverable.yaml").write_text(f"id: {number}\nneeds: []\n")
    return folder


def _contents(folder):
    return {
        p.relative_to(folder): p.readlink() if p.is_symlink() else p.read_bytes() if p.is_file() else None
        for p in folder.rglob("*")
    }


def _check(folder, accepted_id=None, *, tool=HISTORICAL):
    args = ['zsh', str(tool), str(folder)]
    if accepted_id:
        args.append(accepted_id)
    before = _contents(folder.parent)
    result = subprocess.run(args, text=True, capture_output=True,
                            env=dict(os.environ, PYTHON=sys.executable))
    assert _contents(folder.parent) == before
    return result


@pytest.mark.parametrize("missing", ["_STATUS.md", "_CONTEXT.md", "_REFERENCES.md", "_SEMANTIC.md", "deliverable.yaml"])
def test_historical_reader_requires_each_input(tmp_path, missing):
    folder = _historical_folder(tmp_path)
    (folder / missing).unlink()
    result = _check(folder)
    assert result.returncode == 1 and missing in result.stdout


@pytest.mark.parametrize("identity", ["KTY-01", "KTY-01-01"])
def test_historical_domain_without_a_declaration(tmp_path, identity):
    folder = _historical_folder(tmp_path, identity)
    assert _check(folder).returncode == 0
    (folder / "_SEMANTIC.md").unlink()
    assert _check(folder).returncode == 1


def test_historical_reader_leaves_earlier_dependency_files_in_place(tmp_path):
    folder = _historical_folder(tmp_path, "DEL-123-02")
    (folder / "_DEPENDENCIES.md").write_text("Earlier reading")
    (folder / "Dependencies.csv").write_text("Earlier table")
    assert _check(folder, "DEL-123-02").returncode == 0


@pytest.mark.parametrize('identity', ['DEL-01-01', 'DEL-123-02', 'DEL-12-03_Accepted-suffix'])
def test_historical_reader_identity_binding(tmp_path, identity):
    folder = _historical_folder(tmp_path, identity)
    assert _check(folder, identity).returncode == 0
    assert _check(folder, 'DEL-99-99').returncode == 1
    (folder/'deliverable.yaml').write_text('id: DEL-99-99\nneeds: []\n')
    mismatch = _check(folder, identity)
    assert mismatch.returncode == 1
    assert 'owning deliverable folder' in mismatch.stdout


@pytest.mark.parametrize('contents', ['id: DEL-01-01\nneeds: invalid\n', 'id: DEL-01-01\nid: DEL-01-01\nneeds: []\n', 'id: DEL-01-01\nneeds:\n - from: unknown\n   condition: ""\n'])
def test_min_fileset_rejects_malformed_native_needs(tmp_path, contents):
    folder = _historical_folder(tmp_path)
    (folder/'deliverable.yaml').write_text(contents)
    assert _check(folder).returncode == 1


def test_scope_identity_is_checked_without_requiring_production_completion(tmp_path):
    folder = _historical_folder(tmp_path)
    assert _check(folder).returncode == 0
    (folder/'ScopeOfWork.md').write_text('---\ndeliverable_id: DEL-01-01\n---\n')
    assert _check(folder).returncode == 0  # Only identity is assessed here.
    (folder/'ScopeOfWork.md').write_text('---\ndeliverable_id: DEL-02-01\n---\n')
    mismatch = _check(folder)
    assert mismatch.returncode == 1
    assert 'ScopeOfWork.md deliverable_id' in mismatch.stdout


@pytest.mark.parametrize('name,contents', [
    ('deliverable.yaml', 'id: DEL-01-01\nneeds: []\n'),
    ('ScopeOfWork.md', '---\ndeliverable_id: DEL-01-01\n---\n'),
])
def test_min_fileset_rejects_external_identity_symlinks(tmp_path, name, contents):
    folder = _historical_folder(tmp_path)
    external = tmp_path/'external_identity'
    external.write_text(contents)
    identity_source = folder/name
    if identity_source.exists():
        identity_source.unlink()
    identity_source.symlink_to(external)
    result = _check(folder, 'DEL-01-01')
    assert result.returncode == 1
    assert 'identity source must be a contained regular file' in result.stdout
    assert external.read_text() == contents


@pytest.mark.parametrize("field", ["package_id: PKG-02", "package_id: PKG-01 # comment",
                                   "deliverable_id: DEL-01-01", "schema: unknown"])
def test_historical_scope_checks_supplied_identity_fields(tmp_path, field):
    folder = _historical_folder(tmp_path)
    (folder / "ScopeOfWork.md").write_text(f"---\ndeliverable_id: DEL-01-01\n{field}\n---\n")
    assert _check(folder, "DEL-01-01").returncode == 1


@pytest.mark.parametrize("identity", ["DEL-01-01", "KTY-01-01"])
def test_historical_fileset_rejects_linked_controls_and_folder(tmp_path, identity):
    folder = _historical_folder(tmp_path, identity)
    alias = folder.with_name(identity + "_Alias")
    alias.symlink_to(folder)
    assert _check(alias).returncode == 1
    (folder / "_STATUS.md").unlink()
    (folder / "_STATUS.md").symlink_to(folder / "_CONTEXT.md")
    assert _check(folder).returncode == 1


def test_historical_four_documents_require_a_complete_unmixed_kit(tmp_path):
    folder = _historical_folder(tmp_path)
    for name in KIT:
        (folder / name).write_text(f"# {name}\n\nRetained source.\n")
    assert _check(folder, tool=FOUR_DOCUMENTS).returncode == 0
    for name in KIT:
        document = folder / name
        original = folder / "original"
        document.rename(original)
        missing = _check(folder, tool=FOUR_DOCUMENTS)
        assert missing.returncode == 1 and name in missing.stdout
        document.symlink_to(original)
        linked = _check(folder, tool=FOUR_DOCUMENTS)
        assert linked.returncode == 1 and name in linked.stdout
        document.unlink()
        original.rename(document)
    scope = folder / "ScopeOfWork.md"
    scope.symlink_to(folder / "absent")
    assert _check(folder, tool=FOUR_DOCUMENTS).returncode == 1
    scope.unlink()
    scope.write_text("---\ndeliverable_id: DEL-01-01\n---\n")
    mixed = _check(folder, tool=FOUR_DOCUMENTS)
    assert mixed.returncode == 1 and "mixed" in mixed.stdout


def _snapshot(tmp_path, root):
    # Pin `date` so runs land in the same minute deterministically.
    stub=tmp_path/'bin'
    stub.mkdir(exist_ok=True)
    (stub/'date').write_text('#!/bin/sh\necho 2026-01-01_1200\n')
    (stub/'date').chmod(0o755)
    env=dict(os.environ,PATH=f"{stub}{os.pathsep}{os.environ['PATH']}")
    return subprocess.run(['zsh',str(HERE/'create_snapshot_folder.sh'),str(root),'REV','DEL-01-01'],text=True,capture_output=True,env=env)


def test_snapshot_folder_is_never_reused(tmp_path):
    root=tmp_path/'_Reviews'
    first=_snapshot(tmp_path,root)
    assert first.returncode==0
    assert first.stdout.strip()==f"{root}/REV_DEL-01-01_2026-01-01_1200"
    (Path(first.stdout.strip())/'Decision_Log.md').write_text('frozen')
    second=_snapshot(tmp_path,root)
    assert second.returncode==0
    assert second.stdout.strip()==f"{root}/REV_DEL-01-01_2026-01-01_1200_02"
    assert list(Path(second.stdout.strip()).iterdir())==[]
    assert (Path(first.stdout.strip())/'Decision_Log.md').read_text()=='frozen'


def test_snapshot_folder_fails_rather_than_reuse(tmp_path):
    root=tmp_path/'_Reviews'
    base=root/'REV_DEL-01-01_2026-01-01_1200'
    base.mkdir(parents=True)
    for n in range(2,100):
        Path(f"{base}_{n:02d}").mkdir()
    result=_snapshot(tmp_path,root)
    assert result.returncode==1
    assert result.stdout==''
    assert 'refusing to reuse' in result.stderr


def test_snapshot_pointer_selects_the_printed_folder(tmp_path):
    root = tmp_path / "_Reviews"
    for decision in ("earlier", "later"):
        snapshot = Path(_snapshot(tmp_path, root).stdout.strip())
        (snapshot / "Decision_Log.md").write_text(decision)
        before = _contents(snapshot)
        subprocess.run(["zsh", HERE / "update_latest_pointer.sh", root, snapshot.name],
                       check=True, capture_output=True)
        latest = (root / "_LATEST.md").read_text().splitlines()[0]
        assert latest == f"Latest: {snapshot.name}"
        assert _contents(root / latest.removeprefix("Latest: ")) == before
    assert sorted(p.read_text() for p in root.glob("*/Decision_Log.md")) == ["earlier", "later"]


@pytest.mark.parametrize("occupied", [False, True])
@pytest.mark.parametrize("tool,identity,options", [
    ("package", "PKG-01", []),
    ("package", "CAT-001", []),
    ("deliverable", "DEL-01-01", []),
    ("deliverable", "DEL-123-02_Description", ["--memory"]),
    ("deliverable", "KTY-01", []),
    ("deliverable", "KTY-01-01", ["--memory"]),
])
def test_legacy_creation_refused_without_writes(tmp_path, occupied, tool, identity, options):
    parent = tmp_path / ("execution" if tool == "package" else "1_Working")
    parent.mkdir()
    if occupied:
        target = parent / f"{identity}_Test"
        target.mkdir()
        (target / "empty").touch()
        (target / "_CONTEXT.md").write_text("retained")
        (target / "_MEMORY.md").write_text("earlier memory")
        (target / "empty-directory").mkdir()
        (target / "link").symlink_to(tmp_path)
    _refuse_creation(tmp_path, tool, parent, identity, "Test", *options)


@pytest.mark.parametrize("destination", ["inside", "outside", "dangling"])
def test_legacy_creation_refused_through_links(tmp_path, destination):
    parent = tmp_path / "1_Working"
    parent.mkdir()
    target = (parent if destination == "inside" else tmp_path) / "existing"
    if destination != "dangling":
        target.mkdir()
        (target / "retained.md").write_bytes(b"preserved")
    (parent / "DEL-01-01_Test").symlink_to(target)
    _refuse_creation(tmp_path, "deliverable", parent, "DEL-01-01", "Test", "--memory")


@pytest.mark.parametrize("tool,identity,options", [
    ("package", "CAT-01", []),
    ("deliverable", "KTY-01-01", []),
    ("deliverable", "DEL-01-01", ["--memory"]),
])
@pytest.mark.parametrize("occupied", [False, True])
def test_current_flag_cannot_enable_legacy_operations(tmp_path, tool, identity, options, occupied):
    if occupied:
        (tmp_path / "kept").write_bytes(b"unchanged")
    _refuse_creation(tmp_path, tool, "--current", tmp_path, identity, "Test", *options)


def _refuse_creation(root, tool, *args):
    before = _contents(root)
    script = HERE / f"scaffold_{tool}.sh"
    # Trace the actual zsh entry point so even a failed mkdir or an attempted
    # handoff to a writer is visible. No interpreter is needed for refusal.
    result = subprocess.run(["zsh", "-fx", script, *args], capture_output=True, text=True,
                            env=dict(os.environ, PYTHON=str(root / "missing-python")))
    assert _contents(root) == before
    assert result.returncode == 2 and not result.stdout, result
    lines = result.stderr.splitlines()
    assert any("creation is unsupported" in line for line in lines if not line.startswith("+")), result
    trace = [line.split("> ", 1)[1] for line in lines if line.startswith(f"+{script}:")]
    assert trace and all(line.startswith(("[[ ", "print ", "exit ")) for line in trace), trace
