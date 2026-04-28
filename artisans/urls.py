from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Artisan CRUD
    path('artisans/', views.artisan_list, name='artisan_list'),
    path('artisans/add/', views.artisan_add, name='artisan_add'),
    path('artisans/edit/<int:pk>/', views.artisan_edit, name='artisan_edit'),
    path('artisans/delete/<int:pk>/', views.artisan_delete, name='artisan_delete'),
]