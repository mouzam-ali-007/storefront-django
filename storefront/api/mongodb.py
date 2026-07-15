from django.conf import settings
from pymongo import MongoClient


_client = None


def get_database():
    global _client

    if _client is None:
        _client = MongoClient(settings.MONGODB_URI)

    return _client[settings.MONGODB_NAME]


def get_products_collection():
    return get_database()[settings.MONGODB_PRODUCTS_COLLECTION]
