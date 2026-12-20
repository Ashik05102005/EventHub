from rest_framework import serializers
from .models import Event , Category

class CategorySerializer(serializers.ModelSerializer):
    class Meta :
        model = Category
        fields = '__all__'

class EventSerializer(serializers.ModelSerializer):
    # created_at = serializers.DateTimeField(read_only = True)
    category = CategorySerializer(read_only = True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset = Category.objects.all() ,
        source = 'category',
        write_only = True
    )
    organizer = serializers.StringRelatedField(read_only = True)

    class Meta :
        model = Event 
        fields = [
            'id',
            'title',
            'description',
            'category',
            'category_id',
            'organizer',
            'location',
            'event_date',
            'ticket_price',
            'total_tickets',
            'available_tickets',
            'status',
            'created_at'
        ]

        read_only_fields = [
            'id',
            'available_tickets',
            'created_at'
        ]