from dataclasses import dataclass, field
from typing import Dict, Optional


@dataclass
class Outcome:
    name: str
    pool: float = 0.0


@dataclass
class Event:
    event_id: str
    description: str
    outcomes: Dict[str, Outcome]
    base_odds: Dict[str, float]
    commission_rate: float = 0.05
    active: bool = True
    settled_outcome: Optional[str] = None
    commission_collected: float = 0.0

    def total_pool(self) -> float:
        return sum(outcome.pool for outcome in self.outcomes.values())

    def place_bet(self, outcome_name: str, amount: float) -> float:
        if outcome_name not in self.outcomes:
            raise ValueError(f"Issue inconnue: {outcome_name}")
        if amount <= 0:
            raise ValueError("Le montant doit être supérieur à zéro")
        commission = round(amount * self.commission_rate, 2)
        self.commission_collected += commission
        net_amount = amount - commission
        self.outcomes[outcome_name].pool += net_amount
        return commission

    def get_dynamic_odds(self, outcome_name: str) -> float:
        if outcome_name not in self.outcomes:
            raise ValueError(f"Issue inconnue: {outcome_name}")
        base = self.base_odds.get(outcome_name, 1.0)
        own_pool = self.outcomes[outcome_name].pool
        total = self.total_pool()
        if total == 0:
            return round(base, 2)
        other_pool = total - own_pool
        modifier = 1 + ((other_pool - own_pool) / (total + 1)) * 0.4
        modifier = max(modifier, 0.2)
        return round(max(base * modifier, 1.01), 2)

    def get_outcome_share(self, outcome_name: str) -> float:
        total = self.total_pool()
        if total == 0:
            return 0.0
        return round(self.outcomes[outcome_name].pool / total, 4)

    def settle(self, outcome_name: str) -> None:
        if outcome_name not in self.outcomes:
            raise ValueError(f"Issue inconnue: {outcome_name}")
        self.active = False
        self.settled_outcome = outcome_name
