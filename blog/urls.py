from django.urls import path
from .import views
from django.contrib.auth import views as auth_views
from blog.forms import CustomLoginForm

urlpatterns = [
    path('',views.post_list_view,name='post_list_view'),
    path('register/',views.register, name='register'),
    path('login/',auth_views.LoginView.as_view(template_name='login.html',authentication_form=CustomLoginForm),name='login'),
    path('logout/',auth_views.LogoutView.as_view(), name='logout'),
    path('view/<int:post_id>/',views.post_view,name='post_view')
]