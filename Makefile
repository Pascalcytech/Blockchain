.PHONY: build run test up down

IMAGE_NAME=blockchain-betting

build:
	docker build -t $(IMAGE_NAME) .

run:
	docker run --rm -p 5000:5000 $(IMAGE_NAME)

test:
	docker run --rm $(IMAGE_NAME) python -m pytest

up:
	docker compose up --build

down:
	docker compose down
