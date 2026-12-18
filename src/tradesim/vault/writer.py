from pathlib import Path

from .parser import _frontmatter_end
from .schema import StrategyNote

START = "<!-- AUTO-GENERATED: tradesim vault sync -- do not edit between these markers -->"
END = "<!-- END AUTO-GENERATED -->"


def update_strategy_status(
    note: StrategyNote, status: str, last_tested: str, test_history_line: str
) -> None:
    with note.path.open(encoding="utf-8", newline="") as source:
        lines = source.readlines()
    end = _frontmatter_end(lines)
    newline = "\r\n" if lines[0].endswith("\r\n") else "\n"
    updates = {"status": status, "last_tested": last_tested}
    for i in range(1, end):
        key, sep, _ = lines[i].partition(":")
        if sep and key in updates:
            ending = lines[i][len(lines[i].rstrip("\r\n")):]
            lines[i] = f"{key}: {updates[key]}{ending}"

    for i in range(end + 1, len(lines)):
        if lines[i].rstrip() == "## Test history":
            break
    else:
        raise ValueError(f"Missing ## Test history in {note.path}")
    pos = i + 1
    while pos < len(lines) and not lines[pos].startswith("## "):
        pos += 1
    if not lines[pos - 1].endswith(("\n", "\r")):
        lines[pos - 1] += newline
    lines.insert(pos, test_history_line.rstrip("\r\n") + newline)
    note.path.write_text("".join(lines), encoding="utf-8", newline="")


def sync_home(home_path: Path, notes: list) -> None:
    with home_path.open(encoding="utf-8", newline="") as source:
        text = source.read()
    newline = "\r\n" if "\r\n" in text else "\n"
    lines = [
        START,
        "## Status (auto-generated)",
        "| id | name | status | last_tested |",
        "|---|---|---|---|",
    ]
    for note in sorted(notes, key=lambda n: (str(n.status or ""), str(n.id or ""))):
        lines.append(f"| {note.id} | {note.name} | {note.status} | {note.last_tested} |")
    lines.append(END)
    block = newline.join(lines)
    if START in text:
        start = text.index(START)
        end = text.index(END, start) + len(END)
        text = text[:start] + block + text[end:]
    else:
        title = "# Trading Brain: Home" + newline
        pos = text.index(title) + len(title)
        text = text[:pos] + newline + block + newline + text[pos:]
    home_path.write_text(text, encoding="utf-8", newline="")
