from rest_framework import serializers
from .models import CustomerDetail, DocumentCategory, ContactInfo, Documents
from django.contrib.auth.hashers import make_password

class CustomerDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomerDetail
        fields = '__all__'

    def create(self, validated_data):
        validated_data['password'] = make_password(validated_data['password'])
        return super().create(validated_data)

class GetUserRecordDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomerDetail
        exclude = ['password']

class AddDocumentCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = DocumentCategory
        fields = ['document_type', 'document_key', 'document_icon', 'user_email']

class FetchAllDocumentCategoriesSerializer(serializers.ModelSerializer):
    class Meta:
        model = DocumentCategory
        fields = ['document_type', 'document_icon', 'document_key', 'user_email']

class ContactInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactInfo
        fields = ['name', 'email', 'pincode', 'purpose']

class UploadDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Documents
        fields = ['document_type', 'document_key', 'document_file', 'user_email', 'document_name', 'status']

class FetchDocumentsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Documents
        fields = ['id', 'document_type', 'document_key', 'document_file', 'user_email', 'document_name', 'status']

class UpdateDocumentNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = Documents
        fields = ['document_name']
