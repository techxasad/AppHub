from django.urls import path
from . import views

urlpatterns = [
    path('',views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register, name='register'),

    path('add_app/', views.add_app, name='add_app'),
    path('edit_app/<int:pk>/', views.edit_app, name='edit_app'),
    path('delete_app/<int:pk>/', views.delete_app , name='delete_app'),
]

#This means /api/apps/ will return a list of apps and in JSON format.
#The AppViewSet will handle the logic for listing, creating, updating, and deleting apps
from rest_framework.routers import DefaultRouter
from .views import AppViewSet

router = DefaultRouter()
router.register(r'api/apps', AppViewSet, basename='apps')

urlpatterns += router.urls

handlers404 = 'core.views.error_404_view'
handler500 = 'core.views.error_500_view'