from django.urls import path
from .import views
from django.contrib.auth import views as auth_views
from blog.forms import CustomLoginForm

urlpatterns = [
    path('',views.post_list_view,name='post_list_view'),
    path('register/',views.register, name='register'),
    path('login/',auth_views.LoginView.as_view(template_name='login.html',authentication_form=CustomLoginForm),name='login'),
    path('logout/',auth_views.LogoutView.as_view(), name='logout'),
    path('view/<int:post_id>/',views.post_view,name='post_view'),
    path('delete/<int:post_id>/',views.delete_post,name='delete_post'),
    path('write/',views.post_create,name='post_create'),
    path('edit/<int:post_id>/',views.post_edit,name='post_edit'),
    path('profile/edit/', views.profile_edith, name='profile_edith'),
    path('myblogs/',views.my_blogs,name='my_blogs')
]