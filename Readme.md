 # pipenv install django
 # django-admin startproject storefront


#  django-admin --version

# which python

# python3 -m venv venv
# source venv/bin/activate   
  
 pip install


 # App Running 

 # http://127.0.0.1:8000/api/items/


The most important relationship is:


 URL → View → Serializer → Model → Database

And for database structure:

 Model → Migration → Database table


 store-front/
│
├── manage.py
├── db.sqlite3
│
├── store_front/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
└── products/
    ├── migrations/
    │   ├── __init__.py
    │   └── 0001_initial.py
    │
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── models.py
    ├── serializers.py
    ├── views.py
    ├── urls.py
    └── tests.py


python3 manage.py runserver
python3 manage.py makemigrations
python3 manage.py migrate
python3 manage.py createsuperuser
python3 manage.py startapp products