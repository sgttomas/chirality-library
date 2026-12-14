#!/usr/bin/env python3
"""Validate explicitly discoverable workflow entrypoints and optional execution policy."""
import argparse
import json
from pathlib import Path
import yaml
from build_workflow_index import KNOWN_ROLES, NAME_RE, _frontmatter, package_resources, parse_execution

ROLES=set(KNOWN_ROLES)


def validate_workflow_dir(folder, repo_root):
    issues = []
    try:
        if not folder.resolve().is_relative_to(folder.parent.resolve()) or not folder.resolve().is_relative_to(repo_root.resolve()):
            raise ValueError("escaping workflow package")
        package_resources(folder)
        data = _frontmatter(folder / "WORKFLOW.md")
        if data["name"] != folder.name or not NAME_RE.fullmatch(folder.name):
            issues.append("name must match the lowercase-hyphen folder name")
        parse_execution(folder, repo_root, required=False)
    except (OSError, ValueError, TypeError, yaml.YAMLError) as exc:
        issues.append(str(exc))
    return {"workflow": folder.name, "valid": not issues, "issues": issues}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root',nargs='?',type=Path,default=Path(__file__).resolve().parents[2]/'workflows')
    parser.add_argument('--json',action='store_true')
    args=parser.parse_args(); root=args.root.resolve()
    if not root.is_dir(): parser.exit(2,f'ERROR: missing workflows root {root}\n')
    if (root/'catalog.yaml').is_file():
        try:
            from build_workflow_index import validate_and_build
            index=validate_and_build(root.parent)
            generated=root/'index.json'
            expected=json.dumps(index,indent=2,sort_keys=False)+'\n'
            if not generated.is_file() or generated.read_text()!=expected:
                parser.exit(1,'FAIL workflow index: workflows/index.json is missing or stale\n')
        except (OSError,ValueError,KeyError,TypeError,json.JSONDecodeError,yaml.YAMLError) as exc:
            parser.exit(1,f'FAIL workflow catalog: {exc}\n')
    results=[validate_workflow_dir(p,root.parent) for p in sorted(root.iterdir()) if p.is_dir() and not p.name.startswith('.')]
    report={'checked_workflow_count':len(results),'invalid_workflow_count':sum(not r['valid'] for r in results),'results':results}
    print(json.dumps(report,indent=2) if args.json else '\n'.join(f"{'PASS' if r['valid'] else 'FAIL'} {r['workflow']}: {'; '.join(r['issues'])}" for r in results))
    return int(bool(report['invalid_workflow_count'] or not results))

if __name__=='__main__': raise SystemExit(main())
