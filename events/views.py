from django.shortcuts import render
from rest_framework.generics import ListAPIView , CreateAPIView , RetrieveAPIView , UpdateAPIView , DestroyAPIView
from .models import Event
from .serializers import EventSerializer
from rest_framework.permissions import AllowAny , IsAuthenticated
import logging


logger = logging.getLogger(__name__)

class EventListView(ListAPIView):
    
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    authentication_classes = []
    permission_classes = [AllowAny]

    filterset_fields = ['category','status','location']

    search_fields = ['title' , 'description' , 'location']

    ordering_fields = ['event_date' , 'ticket_price' , 'created_at']

    ordering = ['event_date']

    def list(self, request, *args, **kwargs):
        logger.info("Student list API accessed")
        try:
            response =  super().list(request, *args, **kwargs)
            logger.info("Student list retrieved successfully")
            return response
        except Exception:
            logger.exception("Error occured in Student List API")
            raise


class EventCreateView(CreateAPIView):

    queryset = Event.objects.all()
    serializer_class = EventSerializer

    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(
            organizer = self.request.user , 
            available_tickets = serializer.validated_data['total_tickets']
        )

class EventRetrieveView(RetrieveAPIView):
    serializer_class = EventSerializer
    queryset = Event.objects.all()

    permission_classes = [AllowAny]

class EventUpdateView(UpdateAPIView):

    queryset = Event.objects.all()
    serializer_class = EventSerializer

    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Event.objects.filter(organizer = self.request.user)

class EventDeleteView(DestroyAPIView):

    queryset = Event.objects.all()
    serializer_class = EventSerializer

    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Event.objects.filter(organizer = self.request.user)