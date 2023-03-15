curl -s --location 'http://0.0.0.0:5000/api/v1/family/' \
--header 'Authorization: Bearer plytixlabchallenge1' \
--header 'Content-Type: application/json' \
--data '  {
    "name": "Books",
    "parent": null,
    "attributes": {
      "author": "str",
      "isbn": "str",
      "publisher": "str",
      "pages": "int"
    }
  }'

curl -s --location 'http://0.0.0.0:5000/api/v1/family/' \
--header 'Authorization: Bearer plytixlabchallenge1' \
--header 'Content-Type: application/json' \
--data '  {
    "name": "Videogames",
    "parent": null,
    "attributes": {
      "publisher:": "str",
      "company:": "str",
      "platform:": "str",
      "genre": "str",
      "pegi": "int"
    }
  }'

curl -s --location 'http://0.0.0.0:5000/api/v1/family/' \
--header 'Authorization: Bearer plytixlabchallenge1' \
--header 'Content-Type: application/json' \
--data '  {
    "name": "Comics",
    "parent": 1,
    "attributes": {
      "artists": "array",
      "format": "str"
    }
  }'

curl -s --location 'http://0.0.0.0:5000/api/v1/family/' \
--header 'Authorization: Bearer plytixlabchallenge1' \
--header 'Content-Type: application/json' \
--data '  {
    "name": "Documentary",
    "parent": 3,
    "attributes": {
      "date": "str"
    }
  }'


curl -s --location --request POST 'http://0.0.0.0:5000/api/v1/product/bulk_load/?url=http%3A%2F%2F127.0.0.1%3A8666%2Fbulk-load-ndjson-prod.json' \
--header 'Authorization: Bearer plytixlabchallenge1'