from pathlib import Path

import yaml

from .schema import StrategyNote


def _frontmatter_end(lines: list[str]) -> int:
    if not lines or lines[0].rstrip() != "---":
        raise ValueError("Missing opening frontmatter delimiter (---)")
    for i in range(1, len(lines)):
        if lines[i].rstrip() == "---":
            return i
    raise ValueError("Missing closing frontmatter delimiter (---)")


def parse_strategy_note(path: Path) -> StrategyNote:
    with path.open(encoding="utf-8", newline="") as source:
        lines = source.readlines()
    end = _frontmatter_end(lines)
    fields = yaml.safe_load("".join(lines[1:end]))
    # Non-mapping YAML supplies none of the required named fields.
    return StrategyNote(path, fields if isinstance(fields, dict) else {}, "".join(lines[end + 1:]))


def validate_strategy_note(note: StrategyNote, strategies_src_dir: Path) -> list[str]:
    required = ("id", "name", "status", "style", "markets", "timeframe", "code", "params")
    errors = [
        f"Missing required field: {key}"
        for key in required if note.frontmatter.get(key) in (None, "")
    ]
    code = note.code
    if code not in (None, ""):
        if not isinstance(code, str):
            errors.append("code must be a path string")
        else:
            code_path = Path(strategies_src_dir) / code
            try:
                if not code_path.exists():
                    errors.append(f"code path does not exist: {code_path}")
            except (OSError, ValueError) as exc:
                errors.append(f"Invalid code path {code_path}: {exc}")
    return errors
