from rest_framework import serializers
from .models import Event, Registration

class EventSerializer(serializers.ModelSerializer):
    created_by = serializers.ReadOnlyField(source='created_by.username')
    seats_remaining = serializers.IntegerField(read_only=True)

    class Meta:
        model = Event
        fields = ['id','title','description','date','time','location','capacity','created_by','is_approved','seats_remaining']
        read_only_fields = ['is_approved']

class RegistrationSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source='user.username')
    event_title = serializers.ReadOnlyField(source='event.title')

    class Meta:
        model = Registration
        fields = ['id','event','event_title','user','registered_at','is_cancelled']
        read_only_fields = ['user','registered_at']

    def validate(self, attrs):
        user = self.context['request'].user
        event = attrs.get('event')
        if not event.is_approved:
            raise serializers.ValidationError('Event not approved yet')
        if event.seats_remaining <= 0:
            raise serializers.ValidationError('Event is full')
        if Registration.objects.filter(event=event, user=user, is_cancelled=False).exists():
            raise serializers.ValidationError('Already registered')
        return attrs

    def create(self, validated_data):
        user = self.context['request'].user
        return Registration.objects.create(user=user, **validated_data)
