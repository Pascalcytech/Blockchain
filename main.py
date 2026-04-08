from blockchain.block import Block
from blockchain.blockchain import Blockchain
from blockchain.event import Event, Outcome
from blockchain.market import OddsMarket
from blockchain.wallet import Wallet


def demo():
    chain = Blockchain(difficulty=2)
    market = OddsMarket()

    event = Event(
        event_id='worldcup_final',
        description='France remporte la Coupe du Monde',
        outcomes={
            'oui': Outcome('oui'),
            'non': Outcome('non')
        },
        base_odds={'oui': 10.0, 'non': 1.2}
    )

    market.create_event(event)

    wallets = {
        'alice': Wallet('alice', balance=1000.0),
        'bob': Wallet('bob', balance=1000.0),
        'carol': Wallet('carol', balance=1000.0),
        'dave': Wallet('dave', balance=1000.0),
        'eve': Wallet('eve', balance=1000.0),
    }

    bets = [
        ('alice', 'oui', 100.0),
        ('bob', 'non', 200.0),
        ('carol', 'oui', 150.0),
        ('dave', 'non', 50.0),
        ('eve', 'oui', 80.0),
    ]

    for user_id, outcome, amount in bets:
        wallet = wallets[user_id]
        wallet.withdraw(amount)
        bet = market.place_bet(user_id, 'worldcup_final', outcome, amount)
        print(f"{user_id} mise {amount}€ sur {outcome} avec cote dynamique {bet.odds}x")

    print("\nRésumé de l'événement :")
    summary = market.get_event_summary('worldcup_final')
    print(summary)

    print("\nMise à jour de l'événement après un tour : France en quart, cotes ajustées")
    event.base_odds = {'oui': 4.0, 'non': 1.5}
    print('Cotes de base actualisées :', event.base_odds)
    print('Cote dynamique "oui" :', event.get_dynamic_odds('oui'))
    print('Cote dynamique "non" :', event.get_dynamic_odds('non'))

    block_data = [bet.to_dict() for bet in market.bets]
    new_block = Block(len(chain.chain), block_data, chain.last_block.hash)
    proof = chain.proof_of_work(new_block)
    added = chain.add_block(new_block, proof)

    print('\nBloc miné et ajouté à la blockchain :', added)
    print('Hash du bloc :', new_block.hash)
    print('Chaîne valide ?', chain.is_chain_valid())

    winners = market.settle_event('worldcup_final', 'oui')
    print('\nParis gagnants :')
    for bet in winners:
        payout = round(bet.amount * bet.odds, 2)
        wallets[bet.user_id].deposit(payout)
        print(f"{bet.user_id} gagne {payout}€ (mise {bet.amount} x {bet.odds})")

    print('\nSoldes finaux :')
    for user_id, wallet in wallets.items():
        print(f"{user_id}: {wallet.balance}€")


if __name__ == '__main__':
    demo()
