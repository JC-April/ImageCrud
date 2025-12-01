from django.urls import path
from . import views

urlpatterns = [
    path('images/', views.get_images, name='images'),
    path('images/<int:pk>/', views.get_image, name='image'),
    path('images/upload/', views.upload_image, name='upload'),
    path('images/update/<int:pk>/', views.update_image, name='update'),
    path('images/delete/<int:pk>/', views.delete_image, name='delete')

]