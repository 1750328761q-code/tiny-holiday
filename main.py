"""Tiny holiday generator for today's make.fun contest."""

from pathlib import Path

def main():
    # Tiny Victory Day: celebrate a completed task with mandated stillness.
    entry_line = "Tiny Victory Day: celebrate one thing you finally got done by doing absolutely nothing for five minutes."
    
    # Use absolute path /output as required by contest harness
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    
    output_file = output_dir / "entry.txt"
    # Write explicitly as UTF-8 without adding extra newlines
    with open(output_file, "w", encoding="utf-8", newline="") as f:
        f.write(entry_line)

if __name__ == "__main__":
    main()
