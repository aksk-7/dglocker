from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

from locker.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('login/', login, name='login'),
    path('signup/', signup, name='signup'),
    path('dashboard/', dashboard, name='dashboard'),
    path('contact_us/', ContactUs, name='contact_us'),
    path('about_us/', AboutUs, name='about_us'),
    path('api/create_user/', CreateUser, name='create_user'),
    path('login_view/', LoginView, name='login_view'),
    path('get_user_record_detail/', GetUserRecordDetail, name='get_user_record_detail'),
    path('add_document_category/', AddDocumentCategory, name='add_document_category'),
    path('fetch_all_document_categories/', FetchAllDocumentCategories, name='fetch_all_document_categories'),
    path('contact_us_create_user/', ContactUsCreateUser, name='contact_us_create_user'),
    path('user_home/', UserHomePage, name='user_home'),
    path('upload_file/', UploadFile, name='upload_file'),
    path('my_profile/', MyProfile, name='my_profile'),
    path('api/upload_document/', UploadDocument, name='upload_document'),
    path('api/fetch_documents/', FetchDocuments, name='fetch_documents'),
    path('api/update_document_name/', UpdateDocumentName, name='update_document_name'),
    path('api/delete_document/', DeleteDocument, name='delete_document'),
    path('api/update_user_profile/', UpdateUserProfile, name='update_user_profile'),
    path('api/count_total_documents/', CountTotalDocuments, name='count_total_documents'),
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)