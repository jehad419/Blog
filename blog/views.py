from django.shortcuts import render,redirect,get_object_or_404
from blog.models import Post
from django.http import HttpResponse
from blog.models import Category , Post 
from .forms import CustomUserCreationForm
from django.contrib.auth import login, logout , authenticate

def post_list_view(request):
    try:
        categories = Category.objects.all()
        statuses = Post.STATUS_CHOICES 
        posts = Post.objects.all()
        return render(request,'post_list_view.html',context={
            'categories':categories,
            'posts':posts,
            'statuses':statuses
        })
    except Exception as e:
        return HttpResponse(e)
    
def post_view(request,post_id):
    try:
        post = get_object_or_404(Post, id=post_id)
        return render(request , 'post_view.html',context={
            'post':post
        })
    except Exception as e:
        return HttpResponse(e)

def register(request):
    try:
        if request.method == "POST":
            form = CustomUserCreationForm(request.POST)
        else:
            form = CustomUserCreationForm()

        if request.method == "POST":
            if form.is_valid():
                user = form.save()
                login(request,user)
                return redirect('post_list_view')
        return render(request , 'register.html',context={
            'form':form
        })
    except Exception as e:
        return HttpResponse(e)