#!/usr/bin/env python3
"""Select instruction files and check the routing catalog."""

import argparse
import json
import re
import sys
import unicodedata
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORE = ("core/principles.md", "core/output-format.md", "core/validation.md")
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
JSON_BLOCK = re.compile(r"^```json\n(.*?)\n```$", re.M | re.S)
LINK = re.compile(r"!?\[[^\]\n]+\]\(([^)\s]+)\)")


def read(path):
    target = ROOT / path
    if not target.resolve().is_relative_to(ROOT):
        raise ValueError(f"Path outside the repository: {path}")
    return target.read_text(encoding="utf-8")


def json_block(path, markdown):
    blocks = JSON_BLOCK.findall(markdown)
    if len(blocks) != 1:
        raise ValueError(f"{path}: expected one JSON block")
    try:
        return json.loads(blocks[0], object_pairs_hook=unique_object)
    except json.JSONDecodeError as error:
        raise ValueError(f"{path}: {error}") from error


def skill_path(name):
    return f"skills/{name}/SKILL.md"


def workflow_path(name):
    return f"workflows/{name}.md"


def values(value, label):
    if not isinstance(value, list) or any(
        not isinstance(item, str) or not item.strip() for item in value
    ):
        raise ValueError(f"{label}: expected a list of nonempty strings")
    if len(set(value)) != len(value):
        raise ValueError(f"{label}: duplicate entries")
    return value


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def patterns(data, label):
    return tuple(re.compile(pattern, re.I) for pattern in values(data, label))


@dataclass(frozen=True)
class Rule:
    match: tuple[re.Pattern, ...]
    require: tuple[tuple[re.Pattern, ...], ...]
    exclude: tuple[re.Pattern, ...]
    companions: tuple[str, ...]

    @classmethod
    def from_json(cls, config, label):
        if not isinstance(config, dict) or config.keys() - {"match", "require", "exclude", "with"}:
            raise ValueError(f"{label}: invalid rule fields")
        match = patterns(config.get("match"), f"{label}.match")
        require = config.get("require", [])
        if not match or not isinstance(require, list):
            raise ValueError(f"{label}: at least one match is required, and require must be an array")
        groups = tuple(patterns(group, f"{label}.require") for group in require)
        if any(not group for group in groups):
            raise ValueError(f"{label}: empty require group")
        return cls(
            match,
            groups,
            patterns(config.get("exclude", []), f"{label}.exclude"),
            tuple(values(config.get("with", []), f"{label}.with")),
        )

    def excluded(self, query):
        return any(pattern.search(query) for pattern in self.exclude)

    def matches(self, query):
        return (
            not self.excluded(query)
            and any(pattern.search(query) for pattern in self.match)
            and all(any(pattern.search(query) for pattern in group) for group in self.require)
        )


@dataclass(frozen=True)
class Catalog:
    skills: dict[str, Rule]
    workflows: dict[str, list[str]]

    @classmethod
    def load(cls):
        router = read("ROUTER.md")
        routes = [
            link for link in LINK.findall(router)
            if re.fullmatch(r"routes/[a-z0-9]+(?:-[a-z0-9]+)*\.md", link)
        ]
        values(routes, "ROUTER.md route links")
        if not routes:
            raise ValueError("ROUTER.md: no domain routes registered")
        on_disk = {path.relative_to(ROOT).as_posix() for path in (ROOT / "routes").glob("*.md")}
        if set(routes) != on_disk:
            raise ValueError(f"Route files and ROUTER.md differ: {', '.join(sorted(set(routes) ^ on_disk))}")

        skills = {}
        for path in routes:
            config = json_block(path, read(path))
            if not isinstance(config, dict) or not config:
                raise ValueError(f"{path}: expected at least one skill rule")
            for name, rule in config.items():
                if not NAME.fullmatch(name) or name in skills:
                    raise ValueError(f"{path}: invalid or duplicate skill name: {name}")
                skills[name] = Rule.from_json(rule, f"{path}: {name}")

        for name, rule in skills.items():
            if name in rule.companions or set(rule.companions) - skills.keys():
                raise ValueError(f"{name}: companion skills must be other registered skills")

        workflows = json_block("ROUTER.md", router)
        if not isinstance(workflows, dict):
            raise ValueError("ROUTER.md: expected a workflow registry")
        for name, members in workflows.items():
            if not NAME.fullmatch(name):
                raise ValueError(f"ROUTER.md: invalid workflow name: {name}")
            values(members, name)
            if not members or set(members) - skills.keys():
                raise ValueError(f"{name}: workflow requires registered skills")
        return cls(skills, workflows)

    def select(self, query, explicit_skills=(), workflow=None):
        query = unicodedata.normalize("NFKC", query)
        requested_name = query.strip().removeprefix("$").lower()
        if not explicit_skills and workflow is None and requested_name in self.skills:
            explicit_skills = (requested_name,)
        if set(explicit_skills) - self.skills.keys():
            raise ValueError(f"Unknown skills: {', '.join(sorted(set(explicit_skills) - self.skills.keys()))}")
        if workflow is not None and workflow not in self.workflows:
            raise ValueError(f"Unknown workflow: {workflow}")

        skills = list(explicit_skills)
        if not explicit_skills and workflow is None:
            skills = [name for name, rule in self.skills.items() if rule.matches(query)]
            companions = [
                name for source in skills for name in self.skills[source].companions
                if not self.skills[name].excluded(query)
            ]
            skills.extend(companions)

        if workflow is None:
            candidates = [
                name for name, members in self.workflows.items() if set(members).issubset(skills)
            ]
            largest = max((len(self.workflows[name]) for name in candidates), default=0)
            best = [name for name in candidates if len(self.workflows[name]) == largest]
            if len(best) == 1:
                workflow = best[0]

        ordered_skills = list(dict.fromkeys(self.workflows.get(workflow, []) + skills))
        files = [*CORE[:2]]
        if workflow is not None:
            files.append(workflow_path(workflow))
        files.extend(skill_path(name) for name in ordered_skills)
        files.append(CORE[-1])
        return {"workflow": workflow, "skills": ordered_skills, "files": files}


def check(catalog):
    skills_on_disk = {path.parent.name for path in (ROOT / "skills").glob("*/SKILL.md")}
    workflows_on_disk = {path.stem for path in (ROOT / "workflows").glob("*.md")}
    for label, registered, on_disk in (
        ("skills", set(catalog.skills), skills_on_disk),
        ("workflows", set(catalog.workflows), workflows_on_disk),
    ):
        mismatch = registered ^ on_disk
        if mismatch:
            raise ValueError(f"Registered {label} and files differ: {', '.join(sorted(mismatch))}")

    for name in catalog.skills:
        path = skill_path(name)
        front = re.match(r"\A---\n(.*?)\n---\n(\s*\S.*)", read(path), re.S)
        if not front or not re.search(rf"^name: {re.escape(name)}$", front[1], re.M):
            raise ValueError(f"{path}: missing body or mismatched front matter name")
        description = re.search(r"^description: (.+)$", front[1], re.M)
        if len(name) > 64 or not description or not 1 <= len(description[1].strip()) <= 1024:
            raise ValueError(f"{path}: invalid name or one-line description")

    docs = [*ROOT.glob("*.md")]
    for directory in ("core", "routes", "skills", "workflows", "adapters", "templates"):
        docs.extend((ROOT / directory).rglob("*.md"))
    links_checked = 0
    for doc in sorted(docs):
        for link in LINK.findall(read(doc.relative_to(ROOT))):
            if link.startswith("#") or re.match(r"^[a-z][a-z0-9+.-]*:", link, re.I):
                continue
            destination = (doc.parent / link.split("#", 1)[0]).resolve()
            if not destination.is_relative_to(ROOT) or not destination.exists():
                raise ValueError(f"{doc.relative_to(ROOT)}: invalid repository link: {link}")
            links_checked += 1

    cases = json.loads(read("evals/routing/cases.json"), object_pairs_hook=unique_object)
    if not cases:
        raise ValueError("evals/routing/cases.json: no cases found")
    values([case["id"] for case in cases], "eval case IDs")
    failures = []
    for case in cases:
        result = catalog.select(case["input"], case.get("explicit_skills", []), case.get("explicit_workflow"))
        expected = (case["workflow"], case["skills"])
        actual = (result["workflow"], result["skills"])
        if actual != expected:
            failures.append(f"{case['id']}: expected {expected}, got {actual}")
    if failures:
        raise ValueError("\n".join(failures))
    print(f"OK: {len(catalog.skills)} skills, {len(catalog.workflows)} workflows, "
          f"{links_checked} relative links, {len(cases)} routing cases")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    route = commands.add_parser("route", help="select instructions for a request")
    route.add_argument("request", nargs="?", default="", help="task to classify")
    route.add_argument("--skill", action="append", default=[], help="select a skill explicitly, repeatable")
    route.add_argument("--workflow", help="select a workflow explicitly")
    route.add_argument("--context", action="store_true", help="print the selected Markdown instructions")
    commands.add_parser("check", help="validate the catalog, relative links and routing cases")
    args = parser.parse_args()
    try:
        catalog = Catalog.load()
        if args.command == "check":
            check(catalog)
            return 0
        if not (args.request.strip() or args.skill or args.workflow):
            route.error("provide a request, --skill or --workflow")
        result = catalog.select(args.request, args.skill, args.workflow)
        if args.context:
            documents = [f"<!-- {path} -->\n{read(path).rstrip()}" for path in result["files"]]
            print("\n\n".join(documents))
        else:
            print(json.dumps(result, ensure_ascii=False, indent=2))
    except (OSError, ValueError, re.error) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
