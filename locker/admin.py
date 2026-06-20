from django.contrib import admin

from .models import CustomerDetail, DocumentCategory, ContactInfo, Documents
admin.site.register(CustomerDetail)
admin.site.register(DocumentCategory)
admin.site.register(ContactInfo)
admin.site.register(Documents)