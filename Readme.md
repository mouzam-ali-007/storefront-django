# Store Front API

Django REST API for product CRUD backed by MongoDB.

## Setup

```bash
pipenv install
```

Set MongoDB connection details if you are not using the defaults:

```bash
export MONGODB_URI="mongodb://localhost:27017/"
export MONGODB_NAME="storefront"
export MONGODB_PRODUCTS_COLLECTION="products"
```

## Run

```bash
pipenv run python manage.py runserver
```

Or activate the environment first:

```bash
pipenv shell
python manage.py runserver
```

## Product endpoints

- `GET /api/products/` - list products
- `POST /api/products/` - create a product
- `GET /api/products/<id>/` - get one product
- `PUT /api/products/<id>/` - replace a product
- `PATCH /api/products/<id>/` - update part of a product
- `DELETE /api/products/<id>/` - delete a product

Example body:

```json
{
  "name": "T-Shirt",
  "price": "19.99",
  "description": "Cotton crew neck"
}
```


GET /api/products/
POST /api/products/
GET /api/products/<id>/
PUT /api/products/<id>/
PATCH /api/products/<id>/
DELETE /api/products/<id>/


The most important relationship is:

URL → View → Serializer → Model → Database

And for database structure:

 Model → Migration → Database table