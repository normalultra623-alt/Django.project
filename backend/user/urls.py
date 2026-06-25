




from django.urls import path
from .import views

urlspatterns= [
path("login/",views.login_view),
path("register/",views.register_view)


]
