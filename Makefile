include ./default-env

.EXPORT_ALL_VARIABLES:

PYTHON=. venv/bin/activate && python

run: requirements
	$(PYTHON) -m uvicorn app.main:app --log-level debug --port ${SERVICE_PORT} --host 0.0.0.0 --workers 1

init_venv:
	python3 -m venv venv

poetry: init_venv
	$(PYTHON) -m pip install -U pip
	$(PYTHON) -m pip install poetry

requirements: poetry
	$(PYTHON) -m poetry install --no-root --only main

requirements-test: poetry
	$(PYTHON) -m poetry update

test: requirements-test
	$(PYTHON) -m poetry run coverage run --source app -m pytest tests

build:
	docker build -f docker-compose/Dockerfile -t plytix-product-service:`$(PYTHON) -m poetry version -s` --rm .

docker-run: build
	docker run --rm -m 100m --env-file default-env -p ${SERVICE_PORT}:${SERVICE_PORT} plytix-product-service:`$(PYTHON) -m poetry version -s`

start-mongodb-docker:
	docker pull mongo
	docker run -d --rm --name test-mongo -p 27017:27017 mongo

stop-mongodb-docker:
	docker stop test-mongo

http-server:
	$(PYTHON) -m http.server 8666 --bind 127.0.0.1 --directory resources/

linter:
	$(PYTHON) -m poetry run flake8 app

coverage:
	$(PYTHON) -m poetry run pytest --cov=app tests/