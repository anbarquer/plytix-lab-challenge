# Plytix lab challenge

## Prerequisites

### Python

You can use [pyenv](https://github.com/pyenv/pyenv) to manage multiple python interpreters. This project uses Python **v3.11.X** 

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

Is recommended to add Docker to sudoers group in order to be able to execute docker commands without sudo [more info](https://docs.docker.com/engine/install/linux-postinstall/).

### Kubectl

You can learn how to install and configure ``kubectl`` with [this guide](https://kubernetes.io/docs/tasks/tools/install-kubectl-linux/)

## Deployment

### K8s files

In order to deploy the new service version we're maintaining two folders with all the needed K8s files:

 - ``kubernetes/dev``: K8s files for development environment.
 - ``kubernetes/prod``: K8s files for production environment.


### Manual

First make sure you're in the correct cluster with this command:
```
  kubectl config current-context
```

Otherwise, you may be deploying in the wrong environment.

You can deploy this service following these steps one by one:

 - Service: ``kubectl apply -f kubernetes/<env>/service.yml``
 - Deployment: ``kubectl apply -f kubernetes/<env>/api/deployment.yml``
 - HPA: ``kubectl apply -f kubernetes/<env>/autoscaler.yml``
 - Secrets: ``kubectl apply -f kubernetes/<env>/secret.yml``
 - ConfigMap: ``kubectl apply -f kubernetes/<env>/config.yml``

**NOTE**: If you need to create the challenge namespace apply the namespace file first

```
  kubectl apply -f kubernetes/namespace.yml; done
```

Or you can apply all of them with this command:

```
  for file in `find kubernetes/<env> -type f -name "*.yml"`; do kubectl apply -f $file; done
```

* ``env=<dev|prod>``

Finally, you can restart the deployment with this command:

```
  kubectl rollout restart deployment `grep -rnw 'kubernetes/<env>' -e 'deployment$' | grep deployment.yml | cut -d ":" -f 4 | sort -u` -n <namespace>
```

* ``namespace=challenge``
* ``env=<dev|prod>``

## Local development

You can use the provided ``docker-compose.yml`` file for local development deployment. This file will deploy a working instance for the API and the worker. Also we're using ``flower`` to monitor tasks and its frontend for the local development environment can be loaded using ``http://0.0.0.0:5555`` address. E.g:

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

## Swagger UI

If you've successfully built and run the project you can check the API docs with [SwaggerUI](https://swagger.io/tools/swagger-ui/):

- ``/docs``
- ``/redoc``

## Code style

* This project uses PEP8 coding style - [PEP8](https://www.python.org/dev/peps/pep-0008/)
* For the sake of convenience there is an exception with the line length. It was extended to 120 characters.
If you think this does not apply to your code style standards then edit the ``setup.cfg``file in the main project
folder and remove the "max-line-length" line.

## Caveats

## Future work

### Caching

* If you're going to a SQL solution then adding a caching layer will increase the performance. Either using a persistent
cache system of in memory.

### Queue

* The used queue system (that is a simple but working solution) does not scale if they're too much requests and more
process accessing to the data due to locking. In Python, you can use [Celery](http://www.celeryproject.org/) or
[Redis](https://redis.io/)

## Credits

This package was highly inspired in **Cookiecutter** project template.
* [Cookiecutter](https://github.com/audreyr/cookiecutter)
* **Antonio Diego Barquero Cuadrado** - [Send mail](mailto:anbarquer@gmail.com)

## License

This project is licensed under the MIT license - see the [LICENSE](LICENSE) file for details.

## Contributing

Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details on the process for submitting merge requests or issues to us.

## Versioning

We use [SemVer](http://semver.org/) for versioning.

## Acknowledgments

* Open source community
* [License chooser](https://choosealicense.com/)
* [Open Sourcing a Python Project the Right Way](https://jeffknupp.com/blog/2013/08/16/open-sourcing-a-python-project-the-right-way/)
* [Keep a Changelog](http://keepachangelog.com/en/1.0.0/)