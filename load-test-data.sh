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
--header 'Authorization: Bearer plytixlabchallenge2' \
--header 'Content-Type: application/json' \
--data '  {
    "name": "Videogames",
    "parent": null,
    "attributes": {
      "publisher:": "str",
      "company:": "str",
      "platform:": "str",
      "genre": "str",
      "pegi": "str"
    }
  }'

curl -s --location 'http://0.0.0.0:5000/api/v1/family/' \
--header 'Authorization: Bearer plytixlabchallenge1' \
--header 'Content-Type: application/json' \
--data '  {
    "name": "Comics",
    "parent": "000000000000000000000001",
    "attributes": {
      "artists": "array",
      "format": "str"
    }
  }'

curl -s --location 'http://0.0.0.0:5000/api/v1/product/' \
--header 'Authorization: Bearer plytixlabchallenge1' \
--header 'Content-Type: application/json' \
--data '{"title": "Ask the Dust", "description": "Vestibulum quam sapien, varius ut, blandit non", "weight": 27.729, "price": 28.3, "custom": null}'


curl -s --location 'http://0.0.0.0:5000/api/v1/product/' \
--header 'Authorization: Bearer plytixlabchallenge1' \
--header 'Content-Type: application/json' \
--data '{"title": "Net Worth", "description": "Cum sociis natoque penatibus", "weight": 27.729, "price": 28.3, "custom": null}'

curl -s --location 'http://0.0.0.0:5000/api/v1/product/' \
--header 'Authorization: Bearer plytixlabchallenge1' \
--header 'Content-Type: application/json' \
--data '{"title": "Best of Youth, The (La meglio gioventù)", "description": "Vivamus in felis eu sapien cursus vestibulum", "weight": 97.185, "price": 16.9, "custom": {"foo": "bar"}}'

curl -s --location 'http://0.0.0.0:5000/api/v1/product/' \
--header 'Authorization: Bearer plytixlabchallenge2' \
--header 'Content-Type: application/json' \
--data '{"title": "Chr eustachian salping", "description": "Unspecified fracture of second metacarpal bone, right hand, subsequent encounter for fracture with nonunion", "weight": 97.185, "price": 16.9, "custom": { "artists": [ "Europe/Helsinki"], "format": "Finland"}}'