"""Check every skill and rebuild the skill tables in README.md from skills.json.

Usage (from the repo root):
    python scripts/build_index.py          # check, then rewrite the README tables
    python scripts/build_index.py --check  # check only, change nothing

Checks:
- every top-level folder with a SKILL.md is listed in skills.json, and every
  entry in skills.json points at a folder that has a SKILL.md
- no skill listed under `removed` in skills.json has come back
- each SKILL.md starts with frontmatter whose `name` matches its folder and
  which has a `description`
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
START, END = "<!-- SKILLS:START -->", "<!-- SKILLS:END -->"


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.S)
    if not m:
        return None
    fields = {}
    for line in m.group(1).splitlines():
        km = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if km:
            fields[km.group(1)] = km.group(2).strip().strip("'\"")
    return fields


def check(index):
    errors = []
    listed = {s["folder"] for s in index["skills"]}
    on_disk = {p.parent.name for p in ROOT.glob("*/SKILL.md")}
    for f in sorted(on_disk - listed):
        errors.append(f"{f}: folder has SKILL.md but is missing from skills.json")
    for f in sorted(listed - on_disk):
        errors.append(f"{f}: listed in skills.json but has no SKILL.md")
    for r in index.get("removed", []):
        if (ROOT / r["name"]).exists():
            errors.append(f"{r['name']}: was removed on purpose ({r['reason']}); delete the folder, don't add it back")
        if r["name"] in listed:
            errors.append(f"{r['name']}: is in both 'skills' and 'removed'")
    for s in index["skills"]:
        if s["area"] not in index["areas"]:
            errors.append(f"{s['folder']}: unknown area '{s['area']}'")
        p = ROOT / s["folder"] / "SKILL.md"
        if not p.exists():
            continue
        fm = frontmatter(p)
        if fm is None:
            errors.append(f"{s['folder']}: SKILL.md has no frontmatter")
            continue
        if fm.get("name") != s["folder"]:
            errors.append(f"{s['folder']}: frontmatter name is '{fm.get('name')}'")
        if "description" not in fm:
            errors.append(f"{s['folder']}: frontmatter has no description")
    return errors


def tables(index):
    out = [f"{len(index['skills'])} skills. Each one is a top-level folder with a `SKILL.md`.", ""]
    for key, title in index["areas"].items():
        rows = [s for s in index["skills"] if s["area"] == key]
        if not rows:
            continue
        out += [f"### {title} ({len(rows)})", "", "| Skill | What it does | Updated |", "| :--- | :--- | :--- |"]
        for s in sorted(rows, key=lambda r: r["name"]):
            note = f" **Follow-up:** {s['follow_up']}" if s.get("follow_up") else ""
            out.append(f"| [`{s['name']}`]({s['folder']}/SKILL.md) | {s['summary']}{note} | {s.get('updated') or '-'} |")
        out.append("")
    removed = index.get("removed", [])
    if removed:
        out += ["### Removed on purpose", "", "These were deleted and must not be added back, even if they still exist in Claude.", ""]
        out += [f"- `{r['name']}` ({r['removed']}): {r['reason']}" for r in removed]
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def main():
    index = json.loads((ROOT / "skills.json").read_text(encoding="utf-8"))
    errors = check(index)
    for e in errors:
        print("ERROR:", e)
    if errors:
        sys.exit(1)
    readme_path = ROOT / "README.md"
    readme = readme_path.read_text(encoding="utf-8")
    if START not in readme or END not in readme:
        sys.exit(f"ERROR: README.md needs the markers {START} and {END}")
    head, rest = readme.split(START, 1)
    _, tail = rest.split(END, 1)
    new = f"{head}{START}\n{tables(index)}{END}{tail}"
    if "--check" in sys.argv:
        if new != readme:
            sys.exit("ERROR: README.md tables are out of date; run python scripts/build_index.py")
        print(f"OK: {len(index['skills'])} skills checked")
        return
    readme_path.write_text(new, encoding="utf-8", newline="\n")
    print(f"OK: {len(index['skills'])} skills checked, README.md updated")


if __name__ == "__main__":
    main()
