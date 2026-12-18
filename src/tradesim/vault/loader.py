import importlib.util
from pathlib import Path

from .schema import StrategyNote


def load_strategy(note: StrategyNote, strategies_pkg_root: Path):
    module_path = Path(strategies_pkg_root) / note.code
    dotted_name = "tradesim." + ".".join(Path(note.code).with_suffix("").parts)
    spec = importlib.util.spec_from_file_location(dotted_name, module_path)
    if spec is None or spec.loader is None:
        raise ValueError(f"Cannot load strategy module at {module_path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    strategy_class = getattr(module, "STRATEGY_CLASS", None)
    if strategy_class is None:
        raise ValueError(f"{module_path} has no STRATEGY_CLASS")
    instance = strategy_class(note.params)
    if instance.id != note.id or instance.timeframe != note.timeframe:
        raise ValueError(
            f"Strategy class {strategy_class.__name__} id/timeframe "
            f"({instance.id}/{instance.timeframe}) does not match note "
            f"{note.path} ({note.id}/{note.timeframe})"
        )
    return instance
