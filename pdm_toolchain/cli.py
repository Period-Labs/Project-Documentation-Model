from __future__ import annotations

import argparse
import json
import pathlib

import yaml

from .content_validator import validate_document_file
from .progress import generate as generate_progress, parse_orders
from .validator import ROOT, audit_graph, load_registry, validate_registry


def _load_yaml(path: pathlib.Path):
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def cmd_validate(args):
    root = pathlib.Path(args.root).resolve()
    registry = load_registry(root)

    if args.paths:
        results = []
        invalid = False
        for value in args.paths:
            path = pathlib.Path(value)
            if not path.is_absolute():
                path = (pathlib.Path.cwd() / path).resolve()
            result = validate_document_file(path, registry, root=root)
            results.append({"path": str(path), **result.as_dict()})
            invalid = invalid or result.result == "invalid"
        print(json.dumps(results, ensure_ascii=False, indent=2))
        return 1 if invalid else 0

    result = validate_registry(registry, root=root)
    print(json.dumps(result.as_dict(), ensure_ascii=False, indent=2))
    return 0 if result.result != "invalid" else 1


def cmd_fixture(args):
    root = pathlib.Path(args.root).resolve()
    registry = load_registry(root)
    fixtures = _load_yaml(root / "fixtures/core-cases.yml")
    failures = []
    for case in fixtures.get("cases") or []:
        result = audit_graph(
            case.get("documents"),
            case.get("translations"),
            registry,
            execution_context=case.get("execution_context"),
            computed=case.get("computed"),
            root=root,
        )
        expected_codes = set(case.get("findings") or [])
        actual_codes = set(result.finding_codes)
        passed = result.result == case.get("expect") and expected_codes.issubset(actual_codes)
        print(f"{'PASS' if passed else 'FAIL'} {case.get('id')} -> {result.result}")
        if not passed:
            failures.append({
                "id": case.get("id"),
                "expected": case.get("expect"),
                "actual": result.as_dict(),
            })
    if failures:
        print(json.dumps(failures, ensure_ascii=False, indent=2))
        return 1
    return 0


def cmd_progress(args):
    path = pathlib.Path(args.ledger).resolve()
    if args.check:
        orders = parse_orders(path.read_text(encoding="utf-8"))
        print(json.dumps({"result": "valid", "work_orders": len(orders)}, ensure_ascii=False))
        return 0
    count = generate_progress(path, pathlib.Path(args.out).resolve(), github=args.github)
    print(json.dumps({"result": "generated", "work_orders": count,
                      "out": str(pathlib.Path(args.out).resolve()), "github": args.github},
                     ensure_ascii=False))
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(prog="pdm")
    parser.add_argument("--root", default=str(ROOT), help="PDM repository root")
    subparsers = parser.add_subparsers(dest="command", required=True)

    validate = subparsers.add_parser(
        "validate",
        help="validate the current PDM registry or one or more managed Markdown documents",
    )
    validate.add_argument("paths", nargs="*", help="managed Markdown document paths")
    validate.set_defaults(func=cmd_validate)

    fixture = subparsers.add_parser("fixture", help="run normative Core fixture cases")
    fixture.set_defaults(func=cmd_fixture)


    progress = subparsers.add_parser(
        "progress", help="render Work Order execution views from Markdown (read-only)"
    )
    progress.add_argument("ledger", help="Markdown Work Order ledger")
    progress.add_argument("--out", default="build/work-orders", help="output folder (MD/HTML/JSON)")
    progress.add_argument("--github", action="store_true", help="fetch current PR and CI via read-only GitHub API")
    progress.add_argument("--check", action="store_true", help="validate ledger only")
    progress.set_defaults(func=cmd_progress)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
