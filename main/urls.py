from django.urls import path

from main.views import *

urlpatterns = [
    path('', home, name='home'),
    path('search/', search, name='search'),
    path('code_detail/<int:pk>/', CodeDetail.as_view(), name='code_detail'),
    path('codes_download/', codes_download, name='codes_download'),
    path('upload_exel/', upload_exel, name='upload_exel')
]
