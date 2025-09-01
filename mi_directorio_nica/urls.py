from django.contrib import admin
from django.urls import path, include
from locales import views as locales_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', locales_views.home_view, name='home_view'),
    path('register/', locales_views.register_view, name='register_view'),
    path('login/', locales_views.login_view, name='login_view'),
    path('logout/', locales_views.logout_view, name='logout_view'),
    # Agrega otras URL para tu proyecto, como una para agregar locales
    # path('agregar_local/', locales_views.agregar_local_view, name='agregar_local'),
]
