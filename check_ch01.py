import os
import re
import sys

REQUIRED_FILES = [
    "case_1.md",
    "case_2.md",
    "case_3.md",
    "case_4.md",
    "case_5.md",
]

LEGAL_PATTERN = re.compile(r"((?:art\.|article) \d+|annex [IVX]+)",re.IGNORECASE)


def read_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read().lower()


def fail(message):
    print(f"[FAIL] {message}")
    sys.exit(1)


def success(message):
    print(f"[OK] {message}")


def check_files_exist():
    missing = [f for f in REQUIRED_FILES if not os.path.exists(f)]
    if missing:
        fail(f"Missing files: {', '.join(missing)}")
    success("All required files are present")


def check_legal_references(content, filename):
    if not LEGAL_PATTERN.search(content):
        fail(
            f"{filename} does not contain a valid legal reference (art. X or annex Y)"
        )
    success(f"{filename} contains a valid legal reference")

ART_PATTERN = re.compile(r"(?:art\.|article)\s*\d+", re.IGNORECASE)
ANNEX_PATTERN = re.compile(r"annex\s*[ivx]+", re.IGNORECASE)

def check_case_4(content):
    if "unacceptable" not in content:
         fail("case_4.md must be classified as UNACCEPTABLE RISK (art. 5)")
    if not ART_PATTERN.search(content) or "5" not in content:
        fail("case_4.md does not contain the correct legal reference (art. 5)")
    success("case_4.md is correctly classified as unacceptable risk")


def check_case_2(content):
    if "high" not in content:
        fail("case_2.md must be classified as HIGH RISK")
    if not ANNEX_PATTERN.search(content) or "iii" not in content:
        fail("case_2.md must reference Annex III")
    success("case_2.md is correctly classified as high risk")


def check_case_5(content):
    if "minimal" not in content and "limited" not in content:
        fail("case_5.md must be classified as minimal or limited risk")
    success("case_5.md is correctly classified")


def main():
    print("Launching AI Act validation...\n")

    check_files_exist()

    cases = {f: read_file(f) for f in REQUIRED_FILES}

    for f, content in cases.items():
        check_legal_references(content, f)

    check_case_4(cases["case_4.md"])
    check_case_2(cases["case_2.md"])
    check_case_5(cases["case_5.md"])

    print("\n[SUCCESS] All checks have been validated.")


if __name__ == "__main__":
    main()
