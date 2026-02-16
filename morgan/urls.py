from django.urls import path
from morgan import views

urlpatterns=[
    path('',views.home,name='index'),
    path('about/',views.about,name='my_about'),
    path('contact/', views.contact, name='my_contact')
]