from django.shortcuts import render
from rest_framework.decorators import api_view  
from rest_framework.response import Response    
from rest_framework import status               
from .serializers import CustomerDetailSerializer, GetUserRecordDetailSerializer, AddDocumentCategorySerializer, FetchAllDocumentCategoriesSerializer, ContactInfoSerializer, UploadDocumentSerializer, FetchDocumentsSerializer, UpdateDocumentNameSerializer
from .models import CustomerDetail, DocumentCategory, ContactInfo, Documents
from django.contrib.auth.hashers import check_password



# Create your views here.
def home(request):
    return render(request, 'home.html')

def login(request):
    return render(request, 'login.html')

def signup(request):
    return render(request, 'signup.html')

def dashboard(request):
    return render(request, 'dashboard.html')

def ContactUs(request):
    return render(request, 'contact_us.html')

def AboutUs(request):
    return render(request, 'about_us.html')

def UserHomePage(request):
    return render(request, 'user_home.html')

def UploadFile(request):
    return render(request, 'upload_flie.html')

def MyProfile(request):
    return render(request, 'my_profile.html')

@api_view(['POST'])
def CreateUser(request):
    print("hii")
    email = request.POST.get('email')
    if CustomerDetail.objects.filter(email=email).exists():
        return Response({'message':'User already exists, login instead.'}, status=status.HTTP_400_BAD_REQUEST) 
    print("Hello")
    print(request.POST.get('user_name'))
    data = {
        "profile_pic": request.FILES.get('profile_pic'),
        "name": request.POST.get('user_name'),
        "email": request.POST.get('user_email'),
        "phone_number": request.POST.get('user_phone'),
        "dob": request.POST.get('user_dob'),
        "address": request.POST.get('user_address'),
        "password": request.POST.get('user_password')
    }
    print("customer data",data)
    serializer = CustomerDetailSerializer(data=data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message":"User created successfully."}, status=status.HTTP_201_CREATED)  
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def LoginView(request):
    user_email = request.data.get('email')
    user_password = request.data.get('password')
    # Check If User Exists
    try:
        user = CustomerDetail.objects.get(email = user_email)
    except CustomerDetail.DoesNotExist:
        return Response({'error': 'User does not exist. Signup Instead.'}, status=status.HTTP_404_NOT_FOUND)
    # Check Password
    if check_password(user_password, user.password):
        return Response({'message':'Login Successful.', 'user_id':user.id, 'user_email':user.email})
    else:
        return Response({'error':'Incorrect Password'}, status=status.HTTP_401_UNAUTHORIZED)

@api_view(['POST'])
def GetUserRecordDetail(request):
    user_email = request.data.get('email')
    try:
        user = CustomerDetail.objects.get(email = user_email)
        serializer = GetUserRecordDetailSerializer(user)
        return Response(serializer.data)
    except CustomerDetail.DoesNotExist:
        return Response({'error':'User does not exist.'}, status=status.HTTP_404_NOT_FOUND)

@api_view(['POST'])
def AddDocumentCategory(request):
    document_type = request.data.get('document_type')
    if not document_type:
        return Response({'message':'document type is required'},status=status.HTTP_400_BAD_REQUEST)
    document_key = document_type.lower().replace(' ','')
    if DocumentCategory.objects.filter(document_key = document_key).exists():
        return Response({'message':'Document category already exists.'}, status=status.HTTP_400_BAD_REQUEST)
    data = request.data.copy()
    data['document_key'] = document_key
    serializer = AddDocumentCategorySerializer(data=data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message':'Document category created successfully'}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def FetchAllDocumentCategories(request):
    document_types = DocumentCategory.objects.all()
    serializer = FetchAllDocumentCategoriesSerializer(document_types, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def ContactUsCreateUser(request):
    serializer = ContactInfoSerializer(data = request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message':'Contact Details Submitted Successfully.'}, status=status.HTTP_201_CREATED)
    print("Failed to submit the details")
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def UploadDocument(request):
    document_type = request.data.get('document_type')
    document_key = request.data.get('document_key')
    user_email = request.data.get('user_email')
    document_file = request.FILES.get('document_file')
    document_name = request.data.get('document_name')
    
    # Validations
    if not document_type:
        return Response({'error': 'Document type is required'}, status=status.HTTP_400_BAD_REQUEST)
    if not document_key:
        return Response({'error': 'Document key is required'}, status=status.HTTP_400_BAD_REQUEST)
    if not user_email:
        return Response({'error': 'User email is required'}, status=status.HTTP_400_BAD_REQUEST)
    if not document_file:
        return Response({'error': 'Document file is required'}, status=status.HTTP_400_BAD_REQUEST)
    if not document_name:
        return Response({'error': 'Document name is required'}, status=status.HTTP_400_BAD_REQUEST)
    
    # Check if user exists
    if not CustomerDetail.objects.filter(email=user_email).exists():
        return Response({'error': 'User does not exist'}, status=status.HTTP_404_NOT_FOUND)
    
    # Check if document category exists
    if not DocumentCategory.objects.filter(document_key=document_key).exists():
        return Response({'error': 'Document category does not exist'}, status=status.HTTP_404_NOT_FOUND)
    
    # Validate file type (optional - add allowed extensions)
    allowed_extensions = ['.pdf', '.doc', '.docx', '.jpg', '.jpeg', '.png', '.txt']
    file_extension = document_file.name.lower().split('.')[-1]
    if f'.{file_extension}' not in allowed_extensions:
        return Response({'error': f'File type .{file_extension} is not allowed. Allowed types: {", ".join(allowed_extensions)}'}, status=status.HTTP_400_BAD_REQUEST)
    
    # Validate file size (max 10MB)
    max_size = 10 * 1024 * 1024  # 10MB
    if document_file.size > max_size:
        return Response({'error': 'File size exceeds 10MB limit'}, status=status.HTTP_400_BAD_REQUEST)
    
    # Validate document name length
    if len(document_name) > 200:
        return Response({'error': 'Document name must not exceed 200 characters'}, status=status.HTTP_400_BAD_REQUEST)
    
    data = {
        'document_type': document_type,
        'document_key': document_key,
        'document_file': document_file,
        'user_email': user_email,
        'document_name': document_name,
        'status': 'active'
    }
    
    serializer = UploadDocumentSerializer(data=data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message': 'Document uploaded successfully'}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def FetchDocuments(request):
    document_key = request.data.get('document_key')
    user_email = request.data.get('user_email')
    
    # Validations
    if not document_key:
        return Response({'error': 'Document key is required'}, status=status.HTTP_400_BAD_REQUEST)
    if not user_email:
        return Response({'error': 'User email is required'}, status=status.HTTP_400_BAD_REQUEST)
    
    # Fetch documents matching both document_key and user_email
    documents = Documents.objects.filter(document_key=document_key, user_email=user_email)
    serializer = FetchDocumentsSerializer(documents, many=True)
    
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(['POST'])
def UpdateDocumentName(request):
    document_id = request.data.get('document_id')
    document_name = request.data.get('document_name')
    user_email = request.data.get('user_email')
    
    # Validations
    if not document_id:
        return Response({'error': 'Document ID is required'}, status=status.HTTP_400_BAD_REQUEST)
    if not document_name:
        return Response({'error': 'Document name is required'}, status=status.HTTP_400_BAD_REQUEST)
    if not user_email:
        return Response({'error': 'User email is required'}, status=status.HTTP_400_BAD_REQUEST)
    
    # Validate document name length
    if len(document_name) > 200:
        return Response({'error': 'Document name must not exceed 200 characters'}, status=status.HTTP_400_BAD_REQUEST)
    
    # Check if document exists and belongs to the user
    try:
        document = Documents.objects.get(id=document_id, user_email=user_email)
    except Documents.DoesNotExist:
        return Response({'error': 'Document not found or does not belong to this user'}, status=status.HTTP_404_NOT_FOUND)
    
    # Update document name
    document.document_name = document_name
    document.save()
    
    return Response({'message': 'Document name updated successfully'}, status=status.HTTP_200_OK)

@api_view(['POST'])
def DeleteDocument(request):
    document_id = request.data.get('document_id')
    user_email = request.data.get('user_email')
    
    # Validations
    if not document_id:
        return Response({'error': 'Document ID is required'}, status=status.HTTP_400_BAD_REQUEST)
    if not user_email:
        return Response({'error': 'User email is required'}, status=status.HTTP_400_BAD_REQUEST)
    
    # Check if document exists and belongs to the user
    try:
        document = Documents.objects.get(id=document_id, user_email=user_email)
    except Documents.DoesNotExist:
        return Response({'error': 'Document not found or does not belong to this user'}, status=status.HTTP_404_NOT_FOUND)
    
    # Delete the document file from storage
    if document.document_file:
        document.document_file.delete(save=False)
    
    # Delete the document record
    document.delete()
    
    return Response({'message': 'Document deleted successfully'}, status=status.HTTP_200_OK)

@api_view(['POST'])
def UpdateUserProfile(request):
    user_email = request.data.get('email')
    name = request.data.get('name')
    phone_number = request.data.get('phone_number')
    dob = request.data.get('dob')
    address = request.data.get('address')
    profile_pic = request.FILES.get('profile_pic')
    
    # Validations
    if not user_email:
        return Response({'error': 'Email is required'}, status=status.HTTP_400_BAD_REQUEST)
    
    # Check if user exists
    try:
        user = CustomerDetail.objects.get(email=user_email)
    except CustomerDetail.DoesNotExist:
        return Response({'error': 'User not found'}, status=status.HTTP_404_NOT_FOUND)
    
    # Update fields if provided
    if name:
        user.name = name
    if phone_number:
        if len(phone_number) > 15:
            return Response({'error': 'Phone number must not exceed 15 characters'}, status=status.HTTP_400_BAD_REQUEST)
        user.phone_number = phone_number
    if dob:
        user.dob = dob
    if address:
        user.address = address
    if profile_pic:
        user.profile_pic = profile_pic
    
    user.save()
    
    return Response({'message': 'Profile updated successfully'}, status=status.HTTP_200_OK)

@api_view(['POST'])
def CountTotalDocuments(request):
    user_email = request.data.get('user_email')
    
    # Validations
    if not user_email:
        return Response({'error': 'User email is required'}, status=status.HTTP_400_BAD_REQUEST)
    
    # Count all documents for the user
    total_documents = Documents.objects.filter(user_email=user_email).count()
    
    return Response({'total_documents': total_documents}, status=status.HTTP_200_OK)
