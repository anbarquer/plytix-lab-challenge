include ./default-env

.EXPORT_ALL_VARIABLES:

PYTHON=. venv/bin/activate && python
DOCKER_COMPOSE := docker compose
DOCKER := docker
SHELL := /bin/bash

run: requirements
	@$(PYTHON) -m uvicorn app.main:app --log-level debug --port ${SERVICE_PORT} --host 0.0.0.0 --workers 1

init_venv:
	python3 -m venv venv

poetry: init_venv
	@$(PYTHON) -m pip install -U pip
	@$(PYTHON) -m pip install poetry

requirements: poetry
	$(PYTHON) -m poetry install --no-root --only main

requirements-test: poetry
	$(PYTHON) -m poetry update

test: requirements-test
	$(PYTHON) -m poetry run coverage run --source app -m pytest tests

build:
	@$(DOCKER) build -t plytix-product-service:`$(PYTHON) -m poetry version -s` --rm .

docker-run: build
	@$(DOCKER) run --rm -m 100m --env-file default-env -p ${SERVICE_PORT}:${SERVICE_PORT} plytix-product-service:`$(PYTHON) -m poetry version -s`

start-mongodb-docker:
	@$(DOCKER_COMPOSE) -f docker-compose/docker-compose.yml up -d --build db

stop-mongodb-docker:
	@$(DOCKER_COMPOSE) -f docker-compose/docker-compose.yml down

http-server:
	@$(PYTHON) -m http.server 8666 --bind 127.0.0.1 --directory resources/

linter:
	@$(PYTHON) -m poetry run flake8 app

coverage:
	@$(PYTHON) -m poetry run pytest --cov=app tests/

load-data:
	@$(SHELL) ./docker-compose/load-challenge-data.sh >> /dev/null && echo "DONE"
