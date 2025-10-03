from django.contrib import admin
from django.urls import path
from cb_app import views


urlpatterns = [
    path('companybrand/',views.Home),
    path('companybrand_update/', views.CBU ),
    path('avatorcreation/', views.AvatorCreation),
    path('avatarcrationupdate/', views.AvatorCreationUpdate),
    path('brandvoice/', views.BrandVoice),
    path('brandvoiceupdate/', views.BrandVoiceUpdate),
    path('everygreen/', views.Everygreen),
    path('social_content/', views.EverygreenSocial),
    path('', views.SignIn, name="signin"),
    path('signup/', views.SignUp)
    
]
