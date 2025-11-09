from django.urls import path
from django.contrib.auth.views import LogoutView
from .views import UserLoginView, dashboard

urlpatterns = [
    path('', UserLoginView.as_view(), name='login'),
    path('dashboard/', dashboard, name='dashboard'),
    path('logout/', LogoutView.as_view(), name='logout'),
]
