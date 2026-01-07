from django.contrib.auth.backends import ModelBackend
from django.contrib.auth import get_user_model

User = get_user_model()

class EmailBackend(ModelBackend):
    """Backend de autenticación que permite login por email o username"""
    
    def authenticate(self, request, username=None, password=None, **kwargs):
        try:
            # Intentar encontrar usuario por email
            user = User.objects.get(email=username)
        except User.DoesNotExist:
            try:
                # Si no existe por email, intentar por username
                user = User.objects.get(username=username)
            except User.DoesNotExist:
                return None
        
        # Verificar la contraseña
        if user.check_password(password) and self.user_can_authenticate(user):
            return user
        return None
    
    def get_user(self, user_id):
        try:
            return User.objects.get(pk=user_id)
        except User.DoesNotExist:
            return None
