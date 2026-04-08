from dataclasses import dataclass, asdict
from typing import Dict, List
from blockchain.event import Event


@dataclass
class BetTransaction:
    user_id: str
    event_id: str
    outcome_name: str
    amount: float
    odds: float

    def to_dict(self):
        return asdict(self)


class OddsMarket:
    def __init__(self):
        self.events: Dict[str, Event] = {}
        self.bets: List[BetTransaction] = []

    def create_event(self, event: Event):
        if event.event_id in self.events:
            raise ValueError("Événement déjà existant")
        self.events[event.event_id] = event

    def place_bet(self, user_id: str, event_id: str, outcome_name: str, amount: float) -> BetTransaction:
        if event_id not in self.events:
            raise ValueError("Événement introuvable")
        event = self.events[event_id]
        if not event.active:
            raise ValueError("Événement déjà clos")
        odds = event.get_dynamic_odds(outcome_name)
        event.place_bet(outcome_name, amount)
        bet = BetTransaction(user_id=user_id, event_id=event_id, outcome_name=outcome_name, amount=amount, odds=odds)
        self.bets.append(bet)
        return bet

    def settle_event(self, event_id: str, outcome_name: str) -> List[BetTransaction]:
        if event_id not in self.events:
            raise ValueError("Événement introuvable")
        event = self.events[event_id]
        event.settle(outcome_name)
        winners = [bet for bet in self.bets if bet.event_id == event_id and bet.outcome_name == outcome_name]
        return winners

    def get_event_summary(self, event_id: str) -> Dict[str, object]:
        if event_id not in self.events:
            raise ValueError("Événement introuvable")
        event = self.events[event_id]
        return {
            'event_id': event.event_id,
            'description': event.description,
            'total_pool': event.total_pool(),
            'commission_collected': event.commission_collected,
            'active': event.active,
            'settled_outcome': event.settled_outcome,
            'outcomes': {
                name: {
                    'pool': outcome.pool,
                    'odds': event.get_dynamic_odds(name),
                    'share': event.get_outcome_share(name)
                }
                for name, outcome in event.outcomes.items()
            }
        }

    def get_all_events_summary(self) -> List[Dict[str, object]]:
        return [self.get_event_summary(event_id) for event_id in self.events]

    def get_bets_for_event(self, event_id: str) -> List[BetTransaction]:
        return [bet for bet in self.bets if bet.event_id == event_id]
