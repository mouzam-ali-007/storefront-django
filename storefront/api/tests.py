from types import SimpleNamespace
from unittest.mock import patch

from bson import ObjectId
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase


class FakeCursor:
    def __init__(self, documents):
        self.documents = documents

    def sort(self, field, direction):
        reverse = direction < 0
        return sorted(
            self.documents,
            key=lambda document: document.get(field),
            reverse=reverse
        )


class FakeProductsCollection:
    def __init__(self):
        self.documents = {}

    def find(self):
        return FakeCursor(list(self.documents.values()))

    def find_one(self, query):
        return self.documents.get(query['_id'])

    def insert_one(self, document):
        document = dict(document)
        document['_id'] = ObjectId()
        self.documents[document['_id']] = document
        return SimpleNamespace(inserted_id=document['_id'])

    def update_one(self, query, update):
        self.documents[query['_id']].update(update['$set'])

    def delete_one(self, query):
        self.documents.pop(query['_id'], None)


class ProductCrudTests(APITestCase):
    def setUp(self):
        self.products = FakeProductsCollection()
        patcher = patch(
            'storefront.api.views.get_products_collection',
            return_value=self.products
        )
        self.addCleanup(patcher.stop)
        patcher.start()

    def test_create_and_list_products(self):
        create_response = self.client.post(
            reverse('product-list'),
            {
                'name': 'T-Shirt',
                'price': '19.99',
                'description': 'Cotton crew neck',
            },
            format='json'
        )

        self.assertEqual(create_response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(create_response.data['name'], 'T-Shirt')
        self.assertEqual(create_response.data['price'], '19.99')
        self.assertIn('id', create_response.data)

        list_response = self.client.get(reverse('product-list'))

        self.assertEqual(list_response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(list_response.data), 1)
        self.assertEqual(list_response.data[0]['name'], 'T-Shirt')

    def test_get_patch_and_delete_product(self):
        create_response = self.client.post(
            reverse('product-list'),
            {
                'name': 'Shoes',
                'price': '49.99',
                'description': '',
            },
            format='json'
        )
        product_id = create_response.data['id']

        detail_response = self.client.get(
            reverse('product-detail', args=[product_id])
        )

        self.assertEqual(detail_response.status_code, status.HTTP_200_OK)
        self.assertEqual(detail_response.data['name'], 'Shoes')

        patch_response = self.client.patch(
            reverse('product-detail', args=[product_id]),
            {'price': '39.99'},
            format='json'
        )

        self.assertEqual(patch_response.status_code, status.HTTP_200_OK)
        self.assertEqual(patch_response.data['price'], '39.99')

        delete_response = self.client.delete(
            reverse('product-detail', args=[product_id])
        )

        self.assertEqual(delete_response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(self.products.documents, {})
