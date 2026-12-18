from pathlib import Path

import pytest
import yaml

from tradesim.vault import load_strategy, parse_strategy_note, validate_strategy_note

ROOT = Path(__file__).resolve().parents[1] / "src/tradesim"
FIELDS = """id: ma-crossover-example
name: Moving Average Crossover
status: idea
style: swing
markets: [US-ETFs]
timeframe: 1d
code: strategies/ma_crossover.py
params: {symbol: SPY, fast: 10, slow: 30}
"""
BODY = "\n# Strategy\n\n## Test history\n"


def make_note(tmp_path, fields=FIELDS):
    path = tmp_path / "Strategy.md"
    path.write_text(f"---\n{fields}---\n{BODY}", encoding="utf-8")
    return parse_strategy_note(path)


def test_valid_note(tmp_path):
    note = make_note(tmp_path)
    assert note.body == BODY
    assert validate_strategy_note(note, ROOT) == []
    assert load_strategy(note, ROOT).params == note.params


def test_missing_style(tmp_path):
    note = make_note(tmp_path, FIELDS.replace("style: swing\n", ""))
    assert validate_strategy_note(note, ROOT) == ["Missing required field: style"]


def test_missing_code_path(tmp_path):
    note = make_note(tmp_path, FIELDS.replace("ma_crossover.py", "missing.py"))
    assert validate_strategy_note(note, ROOT) == [
        f"code path does not exist: {ROOT / 'strategies/missing.py'}"
    ]


def test_unknown_field(tmp_path):
    note = make_note(tmp_path, FIELDS + "evidence: strong\n")
    assert note.frontmatter["evidence"] == "strong"
    assert validate_strategy_note(note, ROOT) == []


def test_non_string_code(tmp_path):
    note = make_note(tmp_path, FIELDS.replace("strategies/ma_crossover.py", "[bad]"))
    assert validate_strategy_note(note, ROOT) == ["code must be a path string"]


@pytest.mark.parametrize("text", ["# Title", "---\nid: example\n"])
def test_missing_delimiter(tmp_path, text):
    path = tmp_path / "broken.md"
    path.write_text(text)
    with pytest.raises(ValueError, match="delimiter"):
        parse_strategy_note(path)


def test_invalid_yaml(tmp_path):
    with pytest.raises(yaml.YAMLError):
        make_note(tmp_path, "params: [\n")


def test_mismatched_strategy(tmp_path):
    note = make_note(tmp_path, FIELDS.replace("1d", "1h"))
    with pytest.raises(ValueError, match="does not match note"):
        load_strategy(note, ROOT)
