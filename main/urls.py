from django.urls import path
from . import views

urlpatterns = [
    path('', views.user_login, name='home'),

    # User URLs
    path('user_personal_reg/', views.user_personal_reg, name='user_personal_reg'),
    path('user_profile_reg/', views.user_profile_reg, name='user_profile_reg'), # Step 2
    path('user_login/', views.user_login, name='user_login'),
    path('user_home_page/', views.user_home_page, name='user_home_page'),
    path('logout/', views.user_logout, name='logout'),

    # Driver URLs
    path('driver_register/', views.driver_registration, name='driver_register'),
    path('driver_login/', views.driver_login, name='driver_login'),
    path('driver_home/', views.driver_home, name='driver_home'),
]