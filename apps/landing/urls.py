from django.urls import path
from . import views

app_name='landing'


urlpatterns = [
    # لیست لندینگ پیج‌ها
    path('landing-pages/', views.LandingPageListView.as_view(), name='landing_page_list'),

    # جزئیات لندینگ پیج
    path('<slug:slug>/', views.LandingPageDetailView.as_view(), name='landing_page_detail'),


]