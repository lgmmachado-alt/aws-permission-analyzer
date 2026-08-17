from pathlib import Path

ROOT = Path("tests")

REPLACEMENTS = {
    "CloudTrailParser.parse(": "CloudTrailParser.parse_record(",
}

updated = 0

for file in ROOT.rglob("test_*.py"):
    text = file.read_text(encoding="utf-8")

    original = text

    for old, new in REPLACEMENTS.items():
        text = text.replace(old, new)

    if text != original:
        file.write_text(text, encoding="utf-8")
        updated += 1
        print(f"[OK] {file}")

print(f"\nArquivos atualizados: {updated}")
