"""IF-30 compares selected package bytes and actual resolver ceilings without adoption."""

import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("compare_skills.py").resolve()


def write_json(path, value):
    path.write_text(json.dumps(value), encoding="utf-8")


def make_source(root, source):
    shutil.copytree(SCRIPT.parents[2] / "agents", root / "agents")
    folder = root / "skills/sample"
    (folder / "resources").mkdir(parents=True)
    write_json(root / "skills/catalog.yaml", {
        "schema": "chirality-skill-catalog/v1",
        "library": {"source": source, "sourceRootId": f"fixture-{source}"},
    })
    (folder / "SKILL.md").write_text("---\nname: sample\ndescription: Read a sample.\n---\nPrivate example.\n")
    (folder / "resources/guide.md").write_text("Private example.\n")
    write_json(folder / "execution.json", {
        "schema_version": 1, "compatible_roles": ["TASK"],
        "tools": {"commands": ["python3 tools/helper.py:private-target/**"]},
    })
    (root / "tools").mkdir()
    (root / "tools/helper.py").write_text("from pathlib import Path\nPath('unexpected-effect').touch()\n")
    return folder


def bundle(folder, description):
    """Create an independent expected binding before handing a bundled copy to the CLI."""
    write_json(folder.parent / "catalog.yaml", {
        "schema": "chirality-skill-catalog/v1",
        "library": {"source": "bundled", "sourceRootId": "chirality-library"},
    })
    (folder / "SKILL.md").write_text(
        f"---\nname: sample\ndescription: {description}\nmetadata:\n"
        "  kind: instruction\n  surface: skill\n---\nPrivate example.\n"
    )
    members = [(str(f.relative_to(folder)), 0o644, hashlib.sha256(f.read_bytes()).hexdigest())
               for f in sorted(folder.rglob("*")) if f.is_file()]
    package = hashlib.sha256(json.dumps(members).encode()).hexdigest()
    trusted = json.dumps({"schema": "chirality-skill-integrity/v1", "packages": {"sample": package}}).encode()
    expected = hashlib.sha256(trusted).hexdigest()
    (folder.parent / "integrity.json").write_bytes(trusted)
    return expected


class CompareSkills(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.work = Path(temp.name)
        self.local = make_source(self.work / "local", "project")
        self.proposed = make_source(self.work / "proposed", "user")
        self.prior = make_source(self.work / "prior", "user")
        (self.work / "local/adoption.md").write_text("Private example.\n")

    def snapshot(self):
        return {f: (f.read_bytes(), f.stat().st_mode) for f in self.work.rglob("*") if f.is_file()}

    def invoke(self, *args):
        before = self.snapshot()
        run = subprocess.run(
            [sys.executable, "-B", SCRIPT, "--local", "local", "--proposed", "proposed", *args],
            cwd=self.work, text=True, capture_output=True,
        )
        self.assertEqual(before, self.snapshot())
        for text in (str(self.work), "Private example", "private-target"):
            self.assertNotIn(text, run.stdout + run.stderr)
        return run

    def report(self, status, *args):
        run = self.invoke(*args)
        self.assertEqual(run.returncode, {"equal": 0, "different": 1}.get(status, 2), run.stdout + run.stderr)
        self.assertEqual(run.stderr, "")
        report = json.loads(run.stdout)
        self.assertEqual(report["status"], status)
        return report

    def test_different_origins_can_agree_without_claiming_history(self):
        report = self.report("equal", "--skill", "sample")
        self.assertEqual(report, self.report("equal", "--skill", "sample"))
        self.assertEqual(report["coverage"], {"requested": 1, "complete": 1, "pairs_compared": 1})
        item = report["comparisons"][0]
        self.assertEqual(item["history"], "unavailable")
        self.assertEqual(item["sources"]["local"]["sourceRootId"], "fixture-project")
        self.assertEqual(item["sources"]["proposed"]["source"], "user")
        self.assertEqual(item["differences"], {"local_to_proposed": {}})

    def test_running_from_a_clean_input_root_preserves_its_files(self):
        root = self.work / "local"
        for name in ("skill_runtime/compare_skills", "skill_runtime/resolve_skill", "skill_runtime/normalize_brief",
                     "validation/skill_package", "validation/method_eligibility"):
            relative = Path("tools") / (name + ".py")
            (root / relative).parent.mkdir(exist_ok=True)
            shutil.copy2(SCRIPT.parents[2] / relative, root / relative)
        before = self.snapshot()
        for invocation in (["-B", "-m", "tools.skill_runtime.compare_skills"], ["tools/skill_runtime/compare_skills.py"]):
            run = subprocess.run(
                [sys.executable, *invocation, "--local", ".", "--proposed", "../proposed", "--skill", "sample"],
                cwd=root, text=True, capture_output=True,
            )
            self.assertEqual(run.returncode, 0, run.stderr)
            self.assertEqual(json.loads(run.stdout)["status"], "equal")
            self.assertEqual(before, self.snapshot())

    def test_three_sources_separate_local_text_and_upstream_restrictions(self):
        entry = self.local / "SKILL.md"
        entry.write_text(entry.read_text().replace("---\nPrivate", "metadata:\n  chirality-origin: private-target\n---\nLocal"))
        (self.proposed / "resources/guide.md").write_text("Replacement\n")
        execution = self.proposed / "execution.json"
        value = json.loads(execution.read_text())
        value["compatible_roles"].append("WORKING_ITEMS")
        value["tools"]["commands"] = ["python3 tools/helper.py:narrower/**"]
        write_json(execution, value)
        result = self.report("different", "--skill", "sample", "--prior", "prior")
        self.assertEqual(result["coverage"]["pairs_compared"], 3)
        item = result["comparisons"][0]
        self.assertEqual(item["history"], "caller-supplied")
        self.assertEqual(item["sources"]["local"]["ancestry_fields"], ["chirality-origin"])
        pairs = item["differences"]
        self.assertEqual(pairs["prior_to_local"], {"files": ["SKILL.md"]})
        self.assertEqual(pairs["prior_to_proposed"]["files"], ["execution.json", "resources/guide.md"])
        self.assertTrue(pairs["prior_to_proposed"]["eligibility"])
        self.assertEqual(pairs["local_to_proposed"]["commands"], ["TASK"])
        self.assertEqual(pairs["local_to_proposed"]["targets"], ["TASK"])

    def test_unchanged_entry_can_have_resource_dependency_and_mode_changes(self):
        def changes():
            return self.report("different", "--skill", "sample")["comparisons"][0]["differences"]["local_to_proposed"]

        guide = self.local / "resources/guide.md"
        guide.write_text("Changed.\n")
        self.assertEqual(changes(), {"files": ["resources/guide.md"]})
        guide.write_bytes((self.proposed / "resources/guide.md").read_bytes())
        guide.chmod(0o755)
        self.assertEqual(changes(), {"file_modes": ["resources/guide.md"]})
        guide.chmod(0o644)
        helper = self.work / "local/tools/helper.py"
        helper.write_text("# changed dependency\n")
        self.assertEqual(changes(), {"dependencies": ["tools/helper.py"]})
        helper.chmod(0o755)
        self.assertEqual(changes()["dependency_modes"], ["tools/helper.py"])

    def test_effective_capabilities_follow_the_registry_and_supplied_ceiling(self):
        registry = self.work / "local/agents/registry.json"
        data = json.loads(registry.read_text())
        data["roles"]["TASK"]["tools"].remove("bash")
        write_json(registry, data)
        pair = self.report("different", "--skill", "sample")["comparisons"][0]
        self.assertEqual(pair["differences"], {"local_to_proposed": {"capabilities": ["TASK"]}})
        write_json(self.work / "policy.json", {"host": {"capabilities": ["read"]}})
        self.report("equal", "--skill", "sample", "--policy", "policy.json")
        data["roles"]["TASK"]["write_scope"] = "private-target"
        write_json(registry, data)
        pair = self.report("different", "--skill", "sample", "--policy", "policy.json")["comparisons"][0]
        self.assertEqual(pair["differences"], {"local_to_proposed": {"role_limits": ["TASK"]}})

    def test_unmarked_copy_without_a_command_limit_cannot_establish_ancestry(self):
        write_json(self.local / "execution.json", {"schema_version": 1, "compatible_roles": ["TASK"]})
        item = self.report("different", "--skill", "sample")["comparisons"][0]
        self.assertEqual(item["history"], "unavailable")
        self.assertEqual(item["sources"]["local"]["ancestry_fields"], [])
        self.assertEqual(item["differences"]["local_to_proposed"]["commands"], ["TASK"])

    def test_empty_missing_and_ambiguous_selections_cannot_pass(self):
        self.assertEqual(self.report("empty")["coverage"]["pairs_compared"], 0)
        missing = self.report("failed", "--skill", "unknown")["comparisons"][0]
        self.assertEqual(missing["sources"]["local"]["error"], "missing-skill")
        conflict = self.report("failed", "--skill", "sample", "--map", "sample", "other")
        self.assertEqual(conflict["comparisons"][0]["error"], "ambiguous-mapping")
        report = self.report("partial", "--skill", "sample", "--skill", "unknown")
        self.assertEqual(report["coverage"], {"requested": 2, "complete": 1, "pairs_compared": 1})

    def test_missing_prior_or_policy_preserves_only_verified_pairs(self):
        item = self.report("partial", "--prior", "absent", "--skill", "sample")["comparisons"][0]
        self.assertEqual(item["history"], "unavailable")
        self.assertEqual(item["differences"], {"local_to_proposed": {}})
        (self.local / "execution.json").unlink()
        item = self.report("partial", "--prior", "prior", "--skill", "sample")["comparisons"][0]
        self.assertEqual(item["sources"]["local"]["error"], "missing-policy")
        self.assertEqual(item["differences"], {"prior_to_proposed": {}})
        self.report("failed", "--skill", "sample")

    def test_unbound_command_preserves_content_comparison_without_policy_agreement(self):
        for folder in (self.local, self.proposed):
            path = folder / "execution.json"
            path.write_text(path.read_text().replace("private-target", "{scope_path}"))
        report = self.report("partial", "--skill", "sample")
        self.assertEqual(report["comparisons"][0]["sources"]["local"]["unresolved_roles"], ["TASK"])
        write_json(self.work / "policy.json", {"bindings": {"scope_path": "private-target"}})
        self.report("equal", "--skill", "sample", "--policy", "policy.json")

    def test_renamed_package_requires_explicit_correspondence(self):
        entry = self.local / "SKILL.md"
        entry.write_text(entry.read_text().replace("name: sample", "name: custom"))
        self.local.rename(self.local.with_name("custom"))
        self.report("failed", "--skill", "sample")
        report = self.report("different", "--prior", "prior", "--map", "custom", "sample", "sample")
        self.assertEqual(report["comparisons"][0]["sources"]["local"]["name"], "custom")

    def test_distinct_bundled_revisions_need_independent_integrity_evidence(self):
        prior = bundle(self.prior, "Earlier sample.")
        proposed = bundle(self.proposed, "Later sample.")
        args = ("--skill", "sample", "--prior", "prior")
        self.report("failed", *args)
        verified = (*args, "--prior-integrity", prior, "--proposed-integrity", proposed)
        item = self.report("different", *verified)["comparisons"][0]
        self.assertEqual(item["differences"]["prior_to_proposed"], {"files": ["SKILL.md"]})
        self.assertEqual(item["sources"]["prior"]["expected_integrity_sha256"], prior)
        self.assertEqual(item["sources"]["proposed"]["source"], "bundled")
        self.report("failed", *args, "--prior-integrity", proposed, "--proposed-integrity", prior)
        bundle(self.proposed, "Changed copy with a matching local manifest.")
        item = self.report("partial", *verified)["comparisons"][0]
        self.assertEqual(item["sources"]["proposed"]["error"], "invalid-package-or-integrity")
        self.assertEqual(set(item["differences"]), {"prior_to_local"})

    def test_invalid_inputs_fail_without_echoing_policy_or_tracebacks(self):
        write_json(self.work / "bad.json", {"private-target": "Private example"})
        for args in (("--policy", "bad.json"), ("--skill", "../private-target"), ("--local", "prior"),
                     ("--proposed-integrity", "private-target"), ("--prior-integrity", "0" * 64)):
            run = self.invoke(*args)
            self.assertEqual(run.returncode, 2)
            self.assertIn("error:", run.stderr)
            self.assertNotIn("Traceback", run.stderr)
        self.report("failed", "--skill", "sample", "--proposed-integrity", "0" * 64)
