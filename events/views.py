from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from .models import Event, Registration
from .serializers import EventSerializer, RegistrationSerializer

class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all().order_by('-date','-time')
    serializer_class = EventSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        qs = super().get_queryset().filter(is_approved=True) if self.request.method == 'GET' else super().get_queryset()
        date = self.request.query_params.get('date')
        location = self.request.query_params.get('location')
        if date:
            qs = qs.filter(date=date)
        if location:
            qs = qs.filter(location__icontains=location)
        return qs

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class RegistrationViewSet(viewsets.ModelViewSet):
    serializer_class = RegistrationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Registration.objects.filter(user=self.request.user)

    @action(detail=True, methods=['post'])
    def cancel(self, request, pk=None):
        registration = self.get_object()
        if registration.user != request.user:
            return Response({'detail':'Not allowed'}, status=status.HTTP_403_FORBIDDEN)
        registration.is_cancelled = True
        registration.save()
        return Response({'status':'cancelled'})
