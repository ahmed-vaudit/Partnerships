"""Look for private details before sharing. Exits with 1 if it finds any."""
import argparse
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP = {".git", "dist", "__pycache__"}
PATTERNS = {
    "email": r"[\w.+-]+@[\w-]+\.[\w.]+",
    "private link": r"(?:docs|drive|mail)\.google\.com/\S+|\S+\.slack\.com/\S+|claude\.ai/(?:chat|artifact)/\S+|calendly\.com/\S+",
    "document ID": r"\b1[\w-]{32,}\b",
    "phone": r"\+?\d{1,2}[ .-]?\(?\d{3}\)?[ .-]\d{3}[ .-]\d{4}\b",
    "key": r"\b(?:sk|ghp|gho|xox[abp])[-_][\w-]{10,}",
}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--words", default="", help="Comma-separated names to look for")
    words = [w.strip() for w in p.parse_args().words.split(",") if w.strip()]
    checks = dict(PATTERNS)
    for w in words:
        checks[f"word '{w}'"] = rf"(?i)\b{re.escape(w)}\b"

    found = 0
    for f in sorted(ROOT.rglob("*")):
        rel = f.relative_to(ROOT)
        if not f.is_file() or SKIP & set(rel.parts):
            continue
        for n, line in enumerate(f.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            for label, pattern in checks.items():
                for m in re.finditer(pattern, line):
                    found += 1
                    print(f"{rel}:{n}: {label}: {m.group(0)}")
    print(f"{found} possible private details found")
    raise SystemExit(1 if found else 0)


if __name__ == "__main__":
    main()
