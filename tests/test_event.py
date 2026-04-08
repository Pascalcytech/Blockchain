import pytest
from blockchain.event import Event, Outcome


def test_event_dynamic_odds_without_bets_returns_base_odds():
    event = Event(
        event_id='coin_flip',
        description='Pile ou face',
        outcomes={'pile': Outcome('pile'), 'face': Outcome('face')},
        base_odds={'pile': 2.0, 'face': 2.0}
    )

    assert event.get_dynamic_odds('pile') == 2.0
    assert event.get_dynamic_odds('face') == 2.0


def test_event_place_bet_collects_commission_and_updates_pool():
    event = Event(
        event_id='test',
        description='Test',
        outcomes={'oui': Outcome('oui'), 'non': Outcome('non')},
        base_odds={'oui': 2.0, 'non': 2.0},
        commission_rate=0.1
    )

    commission = event.place_bet('oui', 100.0)
    assert commission == 10.0
    assert event.commission_collected == 10.0
    assert event.outcomes['oui'].pool == 90.0
    assert event.total_pool() == 90.0


def test_event_dynamic_odds_adjusts_after_bets():
    event = Event(
        event_id='test',
        description='Test',
        outcomes={'oui': Outcome('oui'), 'non': Outcome('non')},
        base_odds={'oui': 2.0, 'non': 2.0}
    )

    event.place_bet('oui', 100.0)
    event.place_bet('non', 50.0)

    odds_oui = event.get_dynamic_odds('oui')
    odds_non = event.get_dynamic_odds('non')

    assert odds_oui < odds_non
    assert odds_oui >= 1.01
    assert odds_non >= 1.01


def test_event_outcome_share_is_calculated_correctly():
    event = Event(
        event_id='test',
        description='Test',
        outcomes={'a': Outcome('a'), 'b': Outcome('b')},
        base_odds={'a': 1.5, 'b': 2.5}
    )

    event.place_bet('a', 50.0)
    event.place_bet('b', 50.0)

    assert event.get_outcome_share('a') == 0.5
    assert event.get_outcome_share('b') == 0.5


def test_event_settle_closes_event():
    event = Event(
        event_id='test',
        description='Test',
        outcomes={'a': Outcome('a'), 'b': Outcome('b')},
        base_odds={'a': 1.5, 'b': 2.5}
    )
    event.settle('b')
    assert not event.active
    assert event.settled_outcome == 'b'
