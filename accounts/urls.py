from django.urls import path , include
from .views import RegisterAPIView , ViewProfileAPIView

urlpatterns = [
    path('register/' , RegisterAPIView.as_view() , name='register'),
    path('me/', ViewProfileAPIView.as_view() , name='view_profile')
]