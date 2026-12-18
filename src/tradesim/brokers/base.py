from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class AccountState:
    cash: float
    equity: float
    buying_power: float


class Broker(ABC):
    @abstractmethod
    def submit_order(self, order): ...

    @abstractmethod
    def cancel_order(self, order_id): ...

    @abstractmethod
    def get_positions(self): ...

    @abstractmethod
    def get_account(self) -> AccountState: ...
