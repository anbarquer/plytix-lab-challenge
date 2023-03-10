# NOTES

This is just a skelleton to aid with the kickstart, but it's not written in stone, so feel free to refactor/modify as you see fit.

As a rule of thumb regarding Product Families heritance, overriding an attribute type is not allowed.

The endpoint signatures are the expected but keep into account the **_owner_** management, this is, the _owner_ must be part of the request somehow.
Implementation it's up to the candidate. 
Remember that user management **is not required** for the challenge.

Many classes are just placeholders, like _config_, _entities_ or _dtos_.
They are declared as **_Dataclasses_**, but if the user prefers, a library for modeling like **Pydantic** or any other it's also fine.
It's not mandatory at all.

Take into account the use of best practices, design patterns and clean code.
Addition of unit tests are a nice to have.

A **Makefile** is provided to run the application:
Run in local:
> make run

Run with _Docker_:
> make docker-run

Start the _HTTP Server_ for serving the bulk files:
> make http-server

Notice that **Dockerfile** is incomplete.

Although additional goals are added to run a **_MongoDB Docker image_**, it is expected for the candidate to provided a better deployment setup.
**Docker Compose** it's fine, but something closer to deploying to **Kubernetes** is preferred (_minikube_ or similar).
