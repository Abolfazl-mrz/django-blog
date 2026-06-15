from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Post
from .forms import PostForm

def home(request):
    post = Post.objects.all()

    return render(
        request,
        "home.html",
        {"post" :post}
    )


def post_detail(request, post_id):
    post = Post.objects.get(id = post_id)
    comment = post.comment_set.all()
    return render(
        request,
        "post_detail.html",
        {"post":post,
         "comment":comment}
    ) 


def post_list(request):
    post = Post.objects.all()
    return render(
        request,
        "post_list.html",
        {"post" : post}
    )

@login_required
def create_post(request):

    if request.method == "POST":
        form = PostForm(request.POST)

        if form.is_valid():
            Post.objects.create(
                title=form.cleaned_data["title"],
                content=form.cleaned_data["content"] 
            )
            messages.success(
                request,
                "پست با موفقیت ایجاد شد"
            )
            return redirect("post_list")
        
    else:
        form = PostForm()

    return render(
        request,
        "create_post.html",
        {"form":form}
    )

@login_required
def edit_post(request, post_id):

    post = get_object_or_404(Post, id=post_id)

    if request.method == "POST":
        post.title = request.POST.get("title")
        post.content = request.POST.get("content")  
        post.save()
        messages.success(
            request,
            "پست با موفقیت ویرایش شد"
        )
        return redirect("post_detail", post_id =post.id)
    return render(
        request,
        "edit_post.html",
        {"post":post}
    )
        

def delete_post(request, post_id):

    post = get_object_or_404(Post, id=post_id)

    if request.method == "POST":
        post.delete()
        messages.success(
            request,
            "پست با موفقیت حذف شد"
        )
        return redirect("post_list")
    
    return render(
        request,
        "delete_post.html",
        {"posts":post}
    )

def register(request):

    if request.method == "POST":
        
        username = request.POST.get("username")
        password = request.POST.get("password")

        User.objects.create_user(
            username=username,
            password=password
        )
        messages.success(
            request,
            "شما ثبت نام کردید"
        )
        return redirect("post_list")
    return render(request, "register.html")

def login_user(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            messages.success(
                request,
                "شما لاگین کردید"
            )
            return redirect("/")
        
    return render(request, "login_user.html")

def logout_user(request):

    logout(request)
    messages.success(
        request,
        "شما از حساب کاربری خود خروج کردید"
    )
    return redirect("home")



