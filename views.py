from rest_framework import generics, permissions
from .filters import JobFilter
from .models import Job
from .permissions import IsEmployerOrReadOnly
from .serializers import JobSerializer, RegisterSerializer

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

class JobListCreateView(generics.ListCreateAPIView):
    queryset = Job.objects.select_related("employer").all()
    serializer_class = JobSerializer
    filterset_class = JobFilter
    search_fields = ["title", "description", "company", "location"]
    ordering_fields = ["created_at", "salary"]
    def perform_create(self, serializer):
        serializer.save(employer=self.request.user)

class JobDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Job.objects.select_related("employer").all()
    serializer_class = JobSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsEmployerOrReadOnly]
