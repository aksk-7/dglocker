from django.db import models

class CustomerDetail(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=15)
    dob = models.DateField()
    address = models.TextField()
    password = models.CharField(max_length=100)
    profile_pic = models.ImageField(upload_to='profile_pics/', null=True, blank=True)

    def __str__(self):
        return self.name

class DocumentCategory(models.Model):
    document_type = models.CharField(max_length=150)
    document_key = models.CharField(max_length=130, unique=True)
    document_icon = models.ImageField(upload_to='doc_icons/', blank=True)
    user_email = models.EmailField(blank=True)
    def __str__(self):
        return f"{self.document_type} - {self.user_email}"
    
class ContactInfo(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    pincode = models.CharField(max_length=6)
    purpose = models.CharField(max_length=500)
    def __str__(self):
        return f"{self.name} - {self.purpose}"
    

class Documents(models.Model):
    document_type = models.CharField(max_length=150)
    document_key = models.CharField(max_length=130)
    document_file = models.FileField(upload_to='documents/')
    user_email = models.EmailField(blank=True)
    document_name = models.CharField(max_length=200, blank=True, null=True)
    status = models.CharField(max_length=50, default='active')
    def __str__(self):
        return f"{self.document_type} - {self.user_email}"
    

