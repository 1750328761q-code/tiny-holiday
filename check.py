from pathlib import Path

p = Path("/output/entry.txt")
print(f"EXISTS: {p.exists()}")
content = p.read_text(encoding="utf-8")
print(f"LENGTH: {len(content)}")
print(f"SINGLE_LINE: {'\n' not in content and '\r' not in content}")
print(f"CONTENT: {content}")
