from abc import ABC, abstractmethod
from dataclasses import dataclass

import pandas as pd


@dataclass
class Context:
    """Strategy state with bars up to and including the current bar only."""

    bars: pd.DataFrame
    current_bar: pd.Series
    positions: dict
    account: object

    def history(self) -> pd.DataFrame:
        return self.bars


class Strategy(ABC):
    id: str = ""
    timeframe: str = ""

    def __init__(self, params: dict) -> None:
        self.params = params

    def on_start(self, context: Context) -> None:
        pass

    @abstractmethod
    def on_bar(self, bar: pd.Series, context: Context) -> list:
        ...

    def on_end_of_day(self, context: Context) -> None:
        pass
