from flask import Flask, render_template, request, redirect, url_for, flash
from blockchain.event import Event, Outcome
from blockchain.market import OddsMarket
from blockchain.wallet import Wallet

app = Flask(__name__)
app.secret_key = 'changeme123'

market = OddsMarket()
wallets = {
    'alice': Wallet('alice', balance=1000.0),
    'bob': Wallet('bob', balance=1000.0),
    'carol': Wallet('carol', balance=1000.0),
    'dave': Wallet('dave', balance=1000.0),
    'eve': Wallet('eve', balance=1000.0),
}


def create_sample_events():
    if market.events:
        return

    market.create_event(Event(
        event_id='worldcup_final',
        description='France remporte la Coupe du Monde',
        outcomes={
            'France': Outcome('France'),
            'Brésil': Outcome('Brésil'),
            'Argentine': Outcome('Argentine')
        },
        base_odds={'France': 10.0, 'Brésil': 4.5, 'Argentine': 3.2}
    ))

    market.create_event(Event(
        event_id='coin_flip',
        description='Pile ou face',
        outcomes={
            'pile': Outcome('pile'),
            'face': Outcome('face')
        },
        base_odds={'pile': 2.0, 'face': 2.0}
    ))

    market.create_event(Event(
        event_id='chess_position',
        description='Position d’échecs: Noir ou Blanc gagne',
        outcomes={
            'blanc': Outcome('blanc'),
            'noir': Outcome('noir'),
            'nulle': Outcome('nulle')
        },
        base_odds={'blanc': 1.8, 'noir': 2.2, 'nulle': 4.5}
    ))


@app.route('/')
def index():
    create_sample_events()
    events = market.get_all_events_summary()
    return render_template('index.html', events=events, wallets=wallets)


@app.route('/event/<event_id>')
def event_detail(event_id):
    if event_id not in market.events:
        flash('Événement introuvable.', 'danger')
        return redirect(url_for('index'))
    event = market.events[event_id]
    summary = market.get_event_summary(event_id)
    bets = market.get_bets_for_event(event_id)
    return render_template('event.html', event=event, summary=summary, bets=bets, wallets=wallets)


@app.route('/bet', methods=['POST'])
def place_bet():
    user_id = request.form.get('user_id')
    event_id = request.form.get('event_id')
    outcome_name = request.form.get('outcome_name')
    amount = request.form.get('amount')

    try:
        amount = float(amount)
        if user_id not in wallets:
            raise ValueError('Utilisateur inconnu')
        wallet = wallets[user_id]
        wallet.withdraw(amount)
        bet = market.place_bet(user_id, event_id, outcome_name, amount)
        flash(f"{user_id} a parié {amount:.2f}€ sur {outcome_name} à {bet.odds}x", 'success')
    except Exception as exc:
        flash(str(exc), 'danger')
    return redirect(url_for('event_detail', event_id=event_id))


@app.route('/settle/<event_id>', methods=['POST'])
def settle_event(event_id):
    outcome_name = request.form.get('outcome_name')
    if event_id not in market.events:
        flash('Événement introuvable.', 'danger')
        return redirect(url_for('index'))

    try:
        winners = market.settle_event(event_id, outcome_name)
        total_paid = 0.0
        for bet in winners:
            payout = round(bet.amount * bet.odds, 2)
            wallets[bet.user_id].deposit(payout)
            total_paid += payout
        flash(f"Événement réglé sur {outcome_name}. {len(winners)} gagnant(s), {total_paid:.2f}€ payés.", 'success')
    except Exception as exc:
        flash(str(exc), 'danger')
    return redirect(url_for('event_detail', event_id=event_id))


if __name__ == '__main__':
    create_sample_events()
    app.run(debug=True, host='0.0.0.0')
