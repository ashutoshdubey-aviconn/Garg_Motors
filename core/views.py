from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from .models import Job
from .serializers import JobSerializer
from rest_framework.response import Response


@api_view(['POST'])
@permission_classes([AllowAny])   # ✅ allow unauthenticated access
def login_api(request):
    username = request.data.get('username')
    password = request.data.get('password')

    user = authenticate(username=username, password=password)

    if user is None:
        return Response({'error': 'Invalid credentials'}, status=400)

    token, _ = Token.objects.get_or_create(user=user)

    return Response({
        'token': token.key,
        'role': 'admin' if user.is_superuser else 'staff',
        'username': user.username
    })
    
    

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def job_list(request):
    user = request.user

    if user.is_superuser:
        jobs = Job.objects.all()
    else:
        jobs = Job.objects.filter(assigned_to=user)

    serializer = JobSerializer(jobs, many=True)
    return Response(serializer.data)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_job(request):
    if not request.user.is_superuser:
        return Response({'error': 'Only admin can create job'}, status=403)

    serializer = JobSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors)