from rest_framework import permissions

class IsPatientOrDoctor(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
              
        # Permissions are only allowed to the user associated with the appointment.
        return obj.patient == request.user or obj.doctor == request.user