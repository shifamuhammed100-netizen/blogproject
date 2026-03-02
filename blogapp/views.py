from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.core.paginator import Paginator
from django.db.models import Q

from .models import Post
from .forms import PostForm


# ---------------- HOME (SEARCH + PAGINATION) ----------------
def home(request):
    posts = Post.objects.all().order_by('-created_at')

    # Search
    query = request.GET.get('q')
    if query:
        posts = posts.filter(
            Q(title__icontains=query) |
            Q(content__icontains=query)
        )

    # Pagination
    paginator = Paginator(posts, 5)   # 5 posts per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'home.html', {
        'page_obj': page_obj,
        'query': query
    })


# ---------------- CREATE POST ----------------
@login_required
def create_post(request):
    form = PostForm(request.POST or None, request.FILES or None)

    if request.method == 'POST' and form.is_valid():
        post = form.save(commit=False)
        post.author = request.user
        post.save()
        return redirect('home')

    return render(request, 'create_post.html', {'form': form})


# ---------------- EDIT POST ----------------
@login_required
def edit_post(request, pk):

    # ✅ TEMP FIX FOR YOUR ERROR
    post = get_object_or_404(Post, pk=pk)

    form = PostForm(
        request.POST or None,
        request.FILES or None,
        instance=post
    )

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect('home')

    return render(request, 'edit_post.html', {
        'form': form,
        'post': post
    })


# ---------------- DELETE POST ----------------
@login_required
def delete_post(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if request.method == "POST":
        post.delete()
        return redirect('home')

    return render(request, 'delete_confirm.html', {'post': post})


# ---------------- REGISTER ----------------
def register(request):
    form = UserCreationForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('login')

    return render(request, 'register.html', {'form': form})