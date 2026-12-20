from django.urls import path , include
from .views import EventListView , EventCreateView , EventRetrieveView , EventDeleteView , EventUpdateView

# router = DefaultRouter()
# router.register('events' , EventViewSet , basename='events')

urlpatterns = [
    path('' , EventListView.as_view() , name='event-list') , 
    path('create/' , EventCreateView.as_view() , name='event-create'),
    path('<int:pk>/', EventRetrieveView.as_view() , name = 'event-detail'),
    path('<int:pk>/update/', EventUpdateView.as_view() , name = 'event-update'),
    path('<int:pk>/delete/', EventDeleteView.as_view() , name = 'event-delete'),
]