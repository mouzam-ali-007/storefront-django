from bson import ObjectId
from bson.decimal128 import Decimal128
from bson.errors import InvalidId
from django.utils import timezone
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .mongodb import get_products_collection
from .serializers import ProductSerializer


def _product_or_none(product_id):
    try:
        object_id = ObjectId(product_id)
    except InvalidId:
        return None

    return get_products_collection().find_one({'_id': object_id})


def _serialize_product(product):
    price = product.get('price', Decimal128('0'))

    if isinstance(price, Decimal128):
        price = price.to_decimal()

    return {
        'id': str(product['_id']),
        'name': product.get('name', ''),
        'price': str(price),
        'description': product.get('description', ''),
        'created_at': product.get('created_at'),
        'updated_at': product.get('updated_at'),
    }


def _validated_product_data(serializer):
    data = dict(serializer.validated_data)

    if 'price' in data:
        data['price'] = Decimal128(data['price'])

    return data


@api_view(['GET', 'POST'])
def product_list(request):
    products = get_products_collection()

    if request.method == 'GET':
        documents = products.find().sort('created_at', -1)
        return Response([_serialize_product(product) for product in documents])

    serializer = ProductSerializer(data=request.data)

    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    now = timezone.now()
    product = _validated_product_data(serializer)
    product['created_at'] = now
    product['updated_at'] = now

    result = products.insert_one(product)
    created = products.find_one({'_id': result.inserted_id})

    return Response(
        _serialize_product(created),
        status=status.HTTP_201_CREATED
    )


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def product_detail(request, product_id):
    products = get_products_collection()
    product = _product_or_none(product_id)

    if product is None:
        return Response(
            {'detail': 'Product not found.'},
            status=status.HTTP_404_NOT_FOUND
        )

    if request.method == 'GET':
        return Response(_serialize_product(product))

    if request.method == 'DELETE':
        products.delete_one({'_id': product['_id']})
        return Response(status=status.HTTP_204_NO_CONTENT)

    serializer = ProductSerializer(
        data=request.data,
        partial=request.method == 'PATCH'
    )

    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    updated_data = _validated_product_data(serializer)
    updated_data['updated_at'] = timezone.now()

    products.update_one(
        {'_id': product['_id']},
        {'$set': updated_data}
    )

    updated = products.find_one({'_id': product['_id']})
    return Response(_serialize_product(updated))
