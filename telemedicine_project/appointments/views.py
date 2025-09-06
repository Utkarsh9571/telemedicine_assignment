from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Appointment
from .serializers import AppointmentSerializers
from .permissions import IsPatientOrDoctor

class AppointmentListCreateView(generics.ListCreateAPIView):
    serializer_class = AppointmentSerializers
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role == 'patient':
            # Patient can only see their own appointments
            return Appointment.objects.filter(patient=user)
        elif user.role == 'doctor':
            # Doctor can only see their own appointments
            return Appointment.objects.filter(doctor=user)
        # Admin will see all appointments
        return Appointment.objects.all()
    

class AppointmentRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializers
    permission_classes = [IsAuthenticated, IsPatientOrDoctor]