from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("calculator/", views.calculator, name="calculator"),
    path("order/", views.order_form, name="order_form"),
    path("register/", views.register_view, name="register"),
    path("login/", views.login_view, name="login"),
    path('logout/', views.logout_view, name='logout'),

]

