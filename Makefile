# Makefile for plytix-product-service
# Licence MIT

.EXPORT_ALL_VARIABLES:

# Variables
.EXPORT_ALL_VARIABLES:
UNAME		:= $(shell uname -s)
IMAGE_HASH  := $(docker images | awk '$1 == "plytix-product-service" { print $3 }')
DOCKER_COMPOSE :=$(docker-compose)

define BROWSER_PYSCRIPT
import os, webbrowser, sys

try:
	from urllib import pathname2url
except:
	from urllib.request import pathname2url

webbrowser.open("file://" + pathname2url(os.path.abspath(sys.argv[1])))
endef
define PRINT_HELP_PYSCRIPT
import re, sys

for line in sys.stdin:
	match = re.match(r'^([a-zA-Z_-]+):.*?## (.*)$$', line)
	if match:
		target, help = match.groups()
		print("* %-20s %s" % (target, help))
endef

BROWSER := python3 -c "$$BROWSER_PYSCRIPT"

debug:	## Debug Makefile itself
	@echo $(UNAME)

help:  	## Show this message
	@python -c "$$PRINT_HELP_PYSCRIPT" < $(MAKEFILE_LIST)

linter:   ## Linter
	@python -m poetry run flake8 app

test:   ## Tests
	@python -m poetry run coverage run --source app -m pytest tests

coverage:   ## Coverage
	@python -m poetry run pytest --cov=app tests/

docker-tag:  ## Tag Docker image
	@docker tag $(IMAGE_HASH) anbarquer/plytix-product-service:0.0.1

docker-login:  ## Push image
	@docker login -u anbarquer -p dckr_pat_8net8mOgdTZV3zZqeEezL2ymoJA

docker-push:  ## Push image
	@docker push anbarquer/plytix-product-service:0.0.1

docker-build:  ## Build docker image
	@docker build -f docker-compose/Dockerfile -t plytix-product-service:0.0.1 .

http-server:  ## Serve bulk load data
	@python -m http.server 8666 --bind 127.0.0.1 --directory resources/

local-up:  ## Start local development environment
	$(DOCKER_COMPOSE) -f docker-compose/docker-compose.yml up --build -d

local-stop:  ## Stop local development environment
	@docker-compose -f ./docker-compose/docker-compose.yml down



