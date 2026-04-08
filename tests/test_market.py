import pytest
from blockchain.event import Event, Outcome
from blockchain.market import OddsMarket


def create_simple_event():
    return Event(
        event_id='match',
        description='Match simple',
        outcomes={'home': Outcome('home'), 'away': Outcome('away')},
        base_odds={'home': 3.0, 'away': 1.5}
    )


def test_market_can_create_and_query_event():
    market = OddsMarket()
    event = create_simple_event()
    market.create_event(event)

    summary = market.get_event_summary('match')
    assert summary['event_id'] == 'match'
    assert summary['active'] is True
    assert summary['outcomes']['home']['pool'] == 0.0


def test_place_bet_creates_bet_and_updates_pool():
    market = OddsMarket()
    event = create_simple_event()
    market.create_event(event)

    bet = market.place_bet('alice', 'match', 'home', 100.0)
    assert bet.user_id == 'alice'
    assert bet.outcome_name == 'home'
    assert bet.amount == 100.0
    assert len(market.bets) == 1

    summary = market.get_event_summary('match')
    assert summary['outcomes']['home']['pool'] > 0.0


def test_settle_event_returns_winners_and_closes():
    market = OddsMarket()
    event = create_simple_event()
    market.create_event(event)
    market.place_bet('alice', 'match', 'home', 100.0)
    market.place_bet('bob', 'match', 'away', 50.0)

    winners = market.settle_event('match', 'home')
    assert len(winners) == 1
    assert winners[0].user_id == 'alice'

    summary = market.get_event_summary('match')
    assert summary['active'] is False
    assert summary['settled_outcome'] == 'home'


def test_place_bet_fails_when_event_closed():
    market = OddsMarket()
    event = create_simple_event()
    market.create_event(event)
    market.settle_event('match', 'home')

    with pytest.raises(ValueError, match='Événement déjà clos'):
        market.place_bet('alice', 'match', 'away', 20.0)
