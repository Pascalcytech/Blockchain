# Projet Blockchain de Paris Dynamiques

Ce projet est une preuve de concept pour un système de paris dynamiques sur blockchain.
Il permet de gérer des événements, de placer des mises sur des issues, et de calculer des cotes qui évoluent selon le montant total investi dans la pool.

## Fonctionnalités

- Blockchain simple avec blocs, transactions et preuve de travail
- Événements de pari avec issues multiples (oui/non, victoire d'une équipe, pile ou face, position d'échecs, etc.)
- Cotes dynamiques calculées à partir des mises déjà placées
- Gestion de portefeuille pour chaque participant
- Exemple d'utilisation avec un événement de Coupe du Monde

## Structure du projet

- `blockchain/block.py` : définition de bloc
- `blockchain/blockchain.py` : chaîne de blocs et validation
- `blockchain/event.py` : événement, issues et calcul des cotes
- `blockchain/market.py` : marché de paris et historique des mises
- `blockchain/wallet.py` : portefeuille simple pour les joueurs
- `main.py` : démonstration et scénario de paris

## Exécution

### Mode démonstration

```bash
python3 main.py
```

### Mode interface web

1. Installer les dépendances :

```bash
pip install -r requirements.txt
```

2. Lancer le serveur :

```bash
python3 app.py
```

3. Ouvrir le navigateur à :

```text
http://127.0.0.1:5000
```

## Mode Docker

1. Construire l'image :

```bash
docker build -t blockchain-betting .
```

2. Lancer le conteneur :

```bash
docker run --rm -p 5000:5000 blockchain-betting
```

3. Ouvrir le navigateur à :

```text
http://127.0.0.1:5000
```

### Avec Docker Compose

```bash
docker compose up --build
```

## Tests

1. Installer les dépendances si nécessaire :

```bash
python3 -m pip install --user -r requirements.txt
```

2. Lancer les tests :

```bash
python3 -m pytest
```

    ou

```bash
python3 -m pytest --cache-clear
```


- Interface web Flask pour consulter les événements et placer des paris.
- Support de plusieurs issues par événement.
- Cotes dynamiques recalculées en fonction des mises déjà placées.
- Commission de 5% collectée sur chaque mise.
- Exemple d'événements : Coupe du Monde, pile ou face, position d'échecs.
