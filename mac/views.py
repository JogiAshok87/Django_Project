from django.shortcuts import render

from django.http import HttpResponse, JsonResponse

from .models import Blog, Contact, ClientInfo, User
from rest_framework.permissions import IsAuthenticated
from django.views.decorators.csrf import csrf_exempt
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status, generics 
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import ClientInfoSerializer, RegisterSerializer, LoginSerializer, DeveloperSerializer, DeveloperUpdateSerializer

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer  # Specify the serializer class to handle user registration data
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data) # Instantiate the serializer with the incoming request data
        serializer.is_valid(raise_exception=True) # Validate the data, raise exception if invalid
        user = serializer.save()  # Save the validated data and create a new user instance
        
        refresh = RefreshToken.for_user(user) # Generate JWT refresh token for the newly created user
        
        # Return a response with success message and JWT tokens (refresh and access)
        return Response({
            "message": "User registered successfully",
            "token": {
                "refresh": str(refresh),  # Refresh token as string
                "access": str(refresh.access_token),  # Access token as string
            }
        }, status=status.HTTP_201_CREATED)
        
class LoginView(generics.GenericAPIView):
    serializer_class = LoginSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']
        refresh = RefreshToken.for_user(user)
        return Response({
            "message": "Login successful",
            "token": {
                "refresh": str(refresh),
                "access": str(refresh.access_token),
            }
        }, status=status.HTTP_200_OK)


@api_view(['GET']) # it is decorator , that indicates that this function should only handle GET requests
def DeveloperList(request):
    developers = User.objects.filter(role="Developer")
    serializer = DeveloperSerializer(developers, many=True)
    return Response(serializer.data)

@api_view(['PUT']) # api_view is decorater, used to define the http methods
@permission_classes([IsAuthenticated])
def DeveloperUpdate(request,pk):
    try:
        user = User.objects.get(pk=pk)
    except User.DoesNotExist:
        return Response({'error':'Developer not found'}, status=status.HTTP_404_NOT_FOUND)
    
    if request.user != user:
        return Response({'error':'You can only edit your own profile'}, status=status.HTTP_403_FORBIDDEN)
    serializer = DeveloperUpdateSerializer(user,data= request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    





        
def home(request):
    post = Blog.objects.all()
    return render(request, 'base.html',{"post":post})

def Form(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        image = request.FILES.get('image')
        if image:
            Contact.objects.create(name=name, email=email, messages=message, image=image)
        else:
            Contact.objects.create(name=name, email=email, messages=message)
        return HttpResponse("Thank you for contacting us!")
    return render(request, 'contact.html')

# @csrf_exempt
@api_view(['POST'])
def Client_info(request):
    serializer = ClientInfoSerializer(data= request.data)
    if serializer.is_valid():
        # Two things happen when above condition executes:
        #     1)DRF checks the incoming data against the serializer’s rules (field types, required fields, max_length, etc.).
        #     Is email a valid email format?
        #     Is age an integer?
        #     Is name not too long?

        # Are all required fields present?
        # 2)If data is correct ✅ → is_valid() returns True.
        # You can then access the cleaned/validated data via serializer.validated_data.
        # 3)If data is wrong ❌ → is_valid() returns False.
        # You can see the error messages in serializer.errors
        
        serializer.save()
        return Response({"message":"Details saved Successfully"},status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
            
    # if request.method == 'POST':
    #     try:
    #         data = json.loads(request.body)
    #         name = data.get('name')
    #         email = data.get('email')
    #         phone = data.get('phone')
    #         status = data.get('status', False)
    #         ClientInfo.objects.create(name=name, email=email, phone=phone, status=status)
    #         return JsonResponse({"message": "Client info saved successfully"}, status=201)
    #     except json.JSONDecodeError:
    #         return JsonResponse({"error": "Invalid JSON"}, status=400)
    # return JsonResponse({"error": "Method not allowed"}, status=405)
@api_view(['GET'])
def ClientInfo_get(request):
    profiles = ClientInfo.objects.all()
    serializer = ClientInfoSerializer(profiles,many=True)
    return Response(serializer.data)

@api_view(['PUT'])
def ClientInfo_update(request, pk): # pk is primary key of the object to be updated
    try:
        profile = ClientInfo.objects.get(pk=pk)
    except ClientInfo.DoesNotExist:
        return Response({"error": "ClientInfo not found"}, status=status.HTTP_404_NOT_FOUND)

    serializer = ClientInfoSerializer(profile, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
def ClientInfo_delete(request, pk):
    try:
        profile = ClientInfo.objects.get(pk=pk)
        profile.delete()
        return Response({"message": "ClientInfo deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    except:
        return Response({"error": "ClientInfo not found"}, status=status.HTTP_404_NOT_FOUND)
        
        
        
        
        


