"""Check that every bundle and playbook builds and has no blanks left."""
import json
import pathlib
import subprocess
import sys
import tempfile
import shutil
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
ALONE = {"chief", "critic-review", "council"}


def main():
    problems = []
    with tempfile.TemporaryDirectory() as tmp:
        copy = pathlib.Path(tmp) / "repo"
        shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns(".git", "dist"))
        bundles = json.loads((copy / "bundles.json").read_text(encoding="utf-8"))
        who = ["--owner", "Test Owner", "--role", "Tester", "--company", "Example Co", "--memory", "TEST-DOC"]
        jobs = [[b] for b in bundles]
        jobs += [["--skill", s.parent.name] for s in sorted((copy / "skills").glob("*/SKILL.md")) if s.parent.name not in ALONE]
        for job in jobs:
            r = subprocess.run([sys.executable, str(copy / "scripts/build.py"), *job, *who], capture_output=True, text=True)
            if r.returncode:
                problems.append(f"{' '.join(job)}: {r.stderr.strip()}")
        built = sorted((copy / "dist").glob("*"))
        for f in built:
            with zipfile.ZipFile(f) as z:
                for n in z.namelist():
                    if "{{" in z.read(n).decode("utf-8"):
                        problems.append(f"{f.name}/{n}: blank left unfilled")
        every = json.loads((copy / "bundles.json").read_text(encoding="utf-8"))["full"]
        for kind, found in (("agents", {p.stem for p in (copy / "agents").glob("*.md")}),
                            ("skills", {p.parent.name for p in (copy / "skills").glob("*/SKILL.md")})):
            for missing in sorted(found ^ set(every[kind])):
                problems.append(f"full bundle and {kind} folder disagree on '{missing}'")
    print(f"{len(jobs)} builds tried, {len(built)} built, {len(problems)} problems")
    for x in problems:
        print("-", x)
    raise SystemExit(1 if problems else 0)


if __name__ == "__main__":
    main()
