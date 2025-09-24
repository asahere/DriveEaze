from django.urls import path
from . import views

urlpatterns = [
    path('', views.user_login, name='home'),  # Root URL
    path('user_personal_reg/', views.user_personal_reg, name='user_personal_reg'),
    path('user_login/', views.user_login, name='user_login'),
    path('user_home_page/', views.user_home_page, name='user_home_page'),
    path('user_car_reg/', views.user_car_reg, name='user_car_reg'),
    path('driver_personal_reg/', views.driver_personal_reg, name='driver_personal_reg'),
    path('driver_doc_reg/', views.driver_doc_reg, name='driver_doc_reg'),
    path('driver_login/', views.driver_login, name='driver_login'),
    path('driver_home/', views.driver_home, name='driver_home'),
]