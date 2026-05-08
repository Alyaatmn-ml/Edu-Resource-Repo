from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('login/', views.user_login, name='login'),
    path('signup/', views.user_signup, name='signup'),
    path('logout/', views.user_logout, name='logout'),
    path('material/<int:pk>/', views.material_detail, name='material_detail'),
    path('material/create/', views.create_material, name='create_material'),
    path('material/<int:pk>/edit/', views.update_material, name='update_material'),
    path('material/<int:pk>/delete/', views.delete_material, name='delete_material'),
    path('category/create/', views.create_category, name='create_category'),
    path('category/<int:pk>/edit/', views.update_category, name='update_category'),
    path('category/<int:pk>/delete/', views.delete_category, name='delete_category'),
]