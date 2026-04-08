import pytest
from blockchain.wallet import Wallet


def test_wallet_deposit_and_withdraw():
    wallet = Wallet('test', balance=100.0)
    wallet.deposit(20.0)
    assert wallet.balance == 120.0

    wallet.withdraw(50.0)
    assert wallet.balance == 70.0


def test_wallet_withdraw_insufficient_balance_raises():
    wallet = Wallet('test', balance=10.0)
    with pytest.raises(ValueError, match='Solde insuffisant'):
        wallet.withdraw(20.0)


def test_wallet_deposit_non_positive_raises():
    wallet = Wallet('test', balance=10.0)
    with pytest.raises(ValueError, match='supérieur à zéro'):
        wallet.deposit(0.0)


def test_wallet_withdraw_non_positive_raises():
    wallet = Wallet('test', balance=10.0)
    with pytest.raises(ValueError, match='supérieur à zéro'):
        wallet.withdraw(-5.0)
