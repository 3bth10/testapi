from rest_framework import permissions , viewsets 
from catalog.serializers import UserSerialiser 
from  django.contrib.auth.models import User


class UserViewSet (viewsets.ModelViewSet) : 
    '''
    api endpoint that allwos users to be viewed and edited
    '''

    queryset = User.objects.all()
    serializer_class = UserSerialiser
    permission_classes = [permissions.AllowAny]
