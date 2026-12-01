from django.shortcuts import render,redirect,get_object_or_404
from blog.models import Post
from django.http import HttpResponse
from blog.models import Category , Post , Comment
from .forms import CustomUserCreationForm , PostForms
from django.contrib.auth import login, logout , authenticate
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .forms import ProfileEditForm , CommentForm
from django.db.models import Q

def post_list_view(request):
    try:
        categories = Category.objects.all()
        statuses = Post.STATUS_CHOICES 
        posts = Post.objects.all()
        query = request.GET.get('search')
        if query:
            posts = posts.filter(
                Q(title__icontains=query) |
                Q(content__icontains=query) 
            )

        category=request.GET.get('category')
        if category and category.isdigit():
            posts = posts.filter(category_name_id=category)

        status = request.GET.get('status')
        if status == 'publised':
            posts = posts.filter(status='publised')

        elif status == 'draft':
            if request.user.is_authenticated:
                posts = posts.filter(
                    status='draft',
                    author=request.user
                )
            else:
                return redirect('login')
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
        if request.method == "POST":
            form = CommentForm(request.POST)

            if form.is_valid():
                comment = form.save(commit=False)
                comment.post = post
                comment.author = request.user

                parent_id = request.POST.get('parent_id')

                if parent_id:
                    parent = get_object_or_404(Comment, id=parent_id,post=post,parent__isnull=True)
                    comment.parent = parent
                comment.save()
                return redirect('post_view',post_id=post.id)
        else:
            form=CommentForm()
        comments = post.comments.filter(parent__isnull=True).select_related('author').prefetch_related('replies__author')
        total_responses = post.comments.count()
        return render(request , 'post_view.html',context={
            'post':post,
            'form':form,
            'comments':comments,
            'total_responses':total_responses
        })
    except Exception as e:
        return HttpResponse(e)

@login_required
def post_create(request):
    try:
        if request.method == "POST":
            form = PostForms(request.POST)
            if form.is_valid():
                post = form.save(commit=False)
                post.author = request.user
                post.save()
                return redirect('post_list_view')
        else:
            form = PostForms()
        return render(request , 'post_create.html',context={
            'form':form,
            'button':'Publish Blog'

        })
    except Exception as e:
        return HttpResponse(e)

@login_required
def post_edit(request,post_id):
    try:
        post = get_object_or_404(Post,id=post_id,author=request.user)
        if request.method == "POST":
            form = PostForms(request.POST,instance=post)
            if form.is_valid():
                post = form.save(commit=False)
                post.author = request.user
                post.save()
                return redirect('post_list_view')
        else:
            form = PostForms(instance=post)
        return render(request , 'post_create.html',context={
            'form':form,
            'button':'Save Changes'
        })
    except Exception as e:
        return HttpResponse(e)


@login_required
def delete_post(request, post_id):
    try:
        post = get_object_or_404(Post, id=post_id,author=request.user)
        post.delete()
        return redirect('post_list_view')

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
    

@login_required
def my_blogs(request):
    posts = Post.objects.filter(author=request.user)
    categories = Category.objects.all()
    statuses = Post.STATUS_CHOICES 
    query = request.GET.get('search')
    if query:
        posts = posts.filter(
            Q(title__icontains=query) |
            Q(content__icontains=query) 
        )

    category=request.GET.get('category')
    if category and category.isdigit():
        posts = posts.filter(category_name_id=category)

    status = request.GET.get('status')
    if status == 'publised':
        posts = posts.filter(status='publised')

    elif status == 'draft':
        if request.user.is_authenticated:
            posts = posts.filter(
                status='draft',
                author=request.user
            )
        else:
            return redirect('login')
    return render(request,'post_list_view.html',context={
        'posts':posts,
        'categories':categories,
        'statuses':statuses
    })

@login_required
def profile_edith(request):

    if request.method == 'POST':
        form = ProfileEditForm(
            request.POST,
            instance=request.user
        )

        if form.is_valid():
            form.save()
            return redirect('post_list_view')

    else:
        form = ProfileEditForm(instance=request.user)

    return render(request, 'profile_edit.html', {
        'form': form
    })