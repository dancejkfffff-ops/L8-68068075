from django.urls import path
from . import views

urlpatterns = [
    path('', views.index_page, name='index'),    # หน้าแรก
    path('form/', views.form_page, name='form'), # หน้าฟอร์ม
    path('about/', views.about_page, name='about'), # หน้าเกี่ยวกับเรา
]