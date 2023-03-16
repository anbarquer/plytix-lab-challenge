# Plytix lab challenge

## Prerequisites

### Python

You can use [pyenv](https://github.com/pyenv/pyenv) to manage multiple python interpreters. This project uses Python __v3.11.X__

[Pyenv command examples](https://github.com/pyenv/pyenv/blob/master/COMMANDS.md)

### Poetry

Before installing any dependencies is recommended to create a Python virtual environment first.

#### Install

``` python3 -m pip install -U poetry ```

[More info](https://python-poetry.org/docs/#installation)

#### Usage

* Activate the virualenv run: ``poetry shell``
* Deactivate virtualenv: ``exit``
* Install all dependencies: ``poetry install``
* Install only production dependencies: ``poetry install --only main``

### Docker

#### Install

Install Docker using this [guide](https://docs.docker.com/engine/install/).

#### Post installation steps (optional)

Is recommended to add Docker to sudoers group in order to be able to execute docker commands without
sudo [more info](https://docs.docker.com/engine/install/linux-postinstall/).

### Kubectl

You can learn how to install and configure ``kubectl``
with [this guide](https://kubernetes.io/docs/tasks/tools/install-kubectl-linux/)

## Deployment

### K8s files

In order to deploy the new service version we're maintaining two folders with all the needed K8s files:

- ``kubernetes/api``: K8s files for product service API
- ``kubernetes/db``: K8s files for MongoDB database

### Manual

First make sure you're in the correct cluster with this command:

```
  kubectl config current-context
```

Otherwise, you may be deploying in the wrong environment.

You can deploy this service following these steps one by one:

- Service: ``kubectl apply -f kubernetes/api/service.yml``
- Deployment: ``kubectl apply -f kubernetes/api/deployment.yml``
- HPA: ``kubectl apply -f kubernetes/api/autoscaler.yml``
- Secrets: ``kubectl apply -f kubernetes/api/secret.yml``
- ConfigMap: ``kubectl apply -f kubernetes/api/config.yml``

**NOTE**: If you need to create the challenge namespace apply the namespace file first

```
  kubectl apply -f kubernetes/namespace.yml; done
```

Or you can apply all of them with this command:

```
  for file in `find kubernetes/api -type f -name "*.yml"`; do kubectl apply -f $file; done
```

Finally, you can restart the deployment with this command:

```
  kubectl rollout restart deployment `grep -rnw 'kubernetes/<env>' -e 'deployment$' | grep deployment.yml | cut -d ":" -f 4 | sort -u` -n <namespace>
```

* ``namespace=challenge``

## Local development

You can use the provided ``docker-compose.yml`` file for local development deployment.

``` docker-compose -f docker-compose/docker-compose.yml up --build ```

If everything goes as expected then you will see something like this:

```
~/plytix-lab-challenge$ docker-compose -f docker-compose/docker-compose.yml up --build
[+] Building 0.4s (12/12) FINISHED                                                                   
 => [internal] load build definition from Dockerfile                                            0.0s
 => => transferring dockerfile: 815B                                                            0.0s
 => [internal] load .dockerignore                                                               0.0s
 => => transferring context: 2B                                                                 0.0s
 => [internal] load metadata for docker.io/library/python:3.11-alpine3.16                       0.4s
 => [1/7] FROM docker.io/library/python:3.11-alpine3.16@sha256:032d0f47ebb7be65eefc6f3a112f655  0.0s
 => [internal] load build context                                                               0.0s
 => => transferring context: 5.18kB                                                             0.0s
 => CACHED [2/7] WORKDIR /plytix-lab-challenge                                                  0.0s
 => CACHED [3/7] RUN apk add --no-cache make &&     addgroup -g 1000 -S plytix-product-service  0.0s
 => CACHED [4/7] RUN chown -R 1000:1000 .                                                       0.0s
 => CACHED [5/7] COPY poetry.lock pyproject.toml /plytix-lab-challenge                          0.0s
 => CACHED [6/7] ADD app app                                                                    0.0s
 => CACHED [7/7] RUN pip install --upgra
 ( ... )
```

## Challenge

### Set up local environment

Every time you start the Python server we're deleting the database in the ``startup`` event in ``app/main.py``.
If you want to store the data between executions then you must delete this code or use other startup event.

* Start MongoDB database: ``make start-mongodb-docker``
* Start Python server: ``make run``

Using other terminal:
* Serve bulk load files: ``make http-server``

And then load the sample test data in other terminal (the last two ones will be blocked)
* Load test data: ``make load-data``

If everything goes as expected then you will see something like this:

```
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:5000 (Press CTRL+C to quit)
INFO:     127.0.0.1:34714 - "POST /api/v1/family/ HTTP/1.1" 201 Created
INFO:     127.0.0.1:34718 - "POST /api/v1/family/ HTTP/1.1" 201 Created
INFO:     127.0.0.1:34730 - "POST /api/v1/family/ HTTP/1.1" 201 Created
INFO:     127.0.0.1:34738 - "POST /api/v1/family/ HTTP/1.1" 201 Created
INFO:     127.0.0.1:34750 - "POST /api/v1/product/bulk_load/?url=http%3A%2F%2F127.0.0.1%3A8666%2Fbulk-load-ndjson-prod.json HTTP/1.1" 200 OK
DEBUG:   plytix-product-service:2023-03-15 17:36:43:bulk_load.py:50:bulk loading products from http://127.0.0.1:8666/bulk-load-ndjson-prod.json
DEBUG:   plytix-product-service:2023-03-15 17:36:44:bulk_load.py:65:bulk loading products from http://127.0.0.1:8666/bulk-load-ndjson-prod.json OK

```

### E2E tests

Now you can test the requirements for this challenge using the following requests:

* Get all the product with text ``extra``:

```
    curl --location 'http://0.0.0.0:5000/api/v1/product/search_by_text/extra/' \
    --header 'Authorization: Bearer plytixlabchallenge1'
```

* Get the product with sku ``f212c6a5-d68e-4fcb-a72e-da49270d4912``:

```
    curl --location 'http://0.0.0.0:5000/api/v1/product/search_by_sku/f212c6a5-d68e-4fcb-a72e-da49270d4912/' \
    --header 'Authorization: Bearer plytixlabchallenge1'
```

* Get the product related to the family ``documentary``:

```
    curl --location 'http://0.0.0.0:5000/api/v1/product/search_by_family/documentary/' \
    --header 'Authorization: Bearer plytixlabchallenge1'
```

* Get all families for ``plytixlabchallenge1`` user:

```
    curl --location 'http://0.0.0.0:5000/api/v1/family/' \
    --header 'Authorization: Bearer plytixlabchallenge1'
```

### Authentication

For this challenge we're using a mocked user service middleware that expects an ``Authorization`` header
with a ``Bearer`` token. If you do not set any ``Authorization`` headers or use an inactive token you'll
receive a ``403 FORBIDDEN`` status code response. These are the mocked users:

```
    'plytixlabchallenge1': {
        'uuid': '24db5072-3a6a-4aa5-b45c-ec6606b49dee',
        'active': True
    },
    'plytixlabchallenge2': {
        'uuid': 'ba50895f-2a40-4b88-bb6e-8859914742b5',
        'active': True,
    },
    'plytixlabchallenge3': {
        'uuid': 'd1a6fe9a-52fa-4b2c-9746-5aec51c73c3e',
        'active': False,
    }
```

In a real world example we can use and IDP like [AWS Cognito](https://aws.amazon.com/es/cognito/), [Keylcoak](https://www.keycloak.org/) or [Okta](https://www.okta.com/)
to store the username, password, roles, realms... In a centralized server that uses OIDC and decode the token in the client using one of the
well known endpoints. You can check an implementation example in ``decode_token`` implementation in the ``auth`` repository.

## Swagger UI

If you've successfully built and run the project you can check the API docs
with [SwaggerUI](https://swagger.io/tools/swagger-ui/):

- ``/docs``
- ``/redoc``

## Code style

* This project uses PEP8 coding style - [PEP8](https://www.python.org/dev/peps/pep-0008/)
* For the sake of convenience there is an exception with the line length. It was extended to 120 characters.
  If you think this does not apply to your code style standards then edit the ``setup.cfg``file in the main project
  folder and remove the "max-line-length" line.

## Future work

### Caching

* Adding a caching layer will increase the performance. Either using a persistent cache system or in memory.

### Queue

* The used queue system (that is a simple but working solution) does not scale if they're too much requests and more
  process accessing to the data due to locking. In Python, you can use [Celery](http://www.celeryproject.org/) or
  [Redis](https://redis.io/)

### Database

* Now we're assuring the consistency in the business logic layer. This is not efficient, we're loading all the database
  in RAM and we're wasting process time in filtering.
  You can set a MongoDB replica set
  the [change_stream](https://pymongo.readthedocs.io/en/stable/api/pymongo/change_stream.html) to listen the database
  events and execute some logic.

* Create [indexes](https://www.mongodb.com/docs/manual/indexes/) in the most queries arguments like ``owner``

* Use a SQL solution like Postgres for the data layer. If you don't have to iterate or search inside the JSON fields you
  can store them using [JSON types](https://www.postgresql.org/docs/current/datatype-json.html)

### Monitoring

* Monitorization with [Sentry](https://docs.sentry.io/platforms/python/guides/fastapi/)

## Credits

This package was highly inspired in **Cookiecutter** project template.

* [Cookiecutter](https://github.com/audreyr/cookiecutter)
* **Antonio Diego Barquero Cuadrado** - [Send mail](mailto:anbarquer@gmail.com)

## License

This project is licensed under the MIT license - see the [LICENSE](LICENSE) file for details.

## Versioning

We use [SemVer](http://semver.org/) for versioning.

## Acknowledgments

* Open source community
* [License chooser](https://choosealicense.com/)
* [Open Sourcing a Python Project the Right Way](https://jeffknupp.com/blog/2013/08/16/open-sourcing-a-python-project-the-right-way/)
* [Keep a Changelog](http://keepachangelog.com/en/1.0.0/)