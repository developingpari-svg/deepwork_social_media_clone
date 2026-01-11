from django.shortcuts import render, redirect, get_object_or_404
from .models import Post
from django.http import HttpResponse
from .forms import PostForm
from django.contrib import messages

def home(request):
    posts = Post.objects.all()
    return render(request, 'post_list.html', {'posts': posts})

def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user  # make sure author is set
            post.save()
            messages.success(request, "Post created successfully!")
            return redirect('home')
        else:
            messages.error(request, "Error creating post. Check the form.")
    else:
        form = PostForm()
    return render(request, 'create_post.html', {'form': form})

def delete_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if post.author == request.user:
        post.delete()
        messages.success(request, "Post deleted successfully!")
    else:
        messages.error(request, "You do not have permission to delete this post.")
    return redirect('home')

def edit_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if post.author != request.user:
        messages.error(request, "You do not have permission to edit this post.")
        return redirect('home')

    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, "Post updated successfully!")
            return redirect('home')
        else:
            messages.error(request, "Error updating post. Check the form.")
    else:
        form = PostForm(instance=post)

    return render(request, 'create_post.html', {'form': form, 'post': post})
