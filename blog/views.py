from django.shortcuts import render, redirect, get_object_or_404
from .models import Post
from .forms import PostForm

def home(request):
    posts = Post.objects.all()

    return render(
        request,
        "home.html",
        {"posts" :posts}
    )

def post_detail(request, post_id):
    posts = Post.objects.get(id = post_id)
    return render(
        request,
        "post_detail.html",
        {"posts":posts}
    ) 

def post_list(request):
    posts = Post.objects.all()
    return render(
        request,
        "post_list.html",
        {"posts" : posts}
    )

def create_post(request):

    if request.method == "POST":
        form = PostForm(request.POST)

        if form.is_valid():
            Post.objects.create(
                title=form.cleaned_data["title"],
                content=form.cleaned_data["content"] 
            )
            return redirect("post_list")
        
    else:
        form = PostForm()

    return render(
        request,
        "create_post.html",
        {"form":form}
    )



        

def edit_post(request, post_id):

    posts = get_object_or_404(Post, id=post_id)

    if request.method == "POST":
        posts.title = request.POST.get("title")
        posts.content = request.POST.get("content")
        posts.save()
        return redirect("post_detail", post_id =posts.id)
    return render(
        request,
        "edit_post.html",
        {"posts":posts}
    )
        


        

def delete_post(request, post_id):

    posts = get_object_or_404(Post, id=post_id)

    if request.method == "POST":
        posts.delete()
        return redirect("post_list")
    
    return render(
        request,
        "delete_post.html",
        {"posts":posts}
    )







