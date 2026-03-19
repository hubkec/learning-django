from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from django.http import JsonResponse
from .models import Post
from .forms import PostForm

def post_list(request):
    posts = Post.objects.filter(published_date__lte=timezone.now()).order_by('published_date')
    return render(request, 'blog/post_list.html', {'posts': posts})


def post_new(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.published_date = timezone.now()
            post.save()
            return redirect('post_detail', pk=post.pk)
    else:
        form = PostForm()

    return render(request, 'blog/post_edit.html', {'form': form})


def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'blog/post_detail.html', {'post': post})


def api_post_list(request):
    if request.method == "GET":
        posts = Post.objects.all()
        data = []
        for post in posts:
            data.append({
                "id": post.id,
                "title": post.title,
                "text": post.text,
            })
        return JsonResponse(data, safe=False)

    return JsonResponse({"error": "Metodo non supportato"}, status=405)

def api_post(request, id):
    if request.method == "GET":
        try:
            post = Post.objects.get(id = id)
            data = {
                "id": post.id,
                "title": post.title,
                "text": post.text,
            }
            return JsonResponse(data)
        except Post.DoesNotExist:
            return JsonResponse({"error": "Post non trovato"}, status=404)

    return JsonResponse({"error": "Metodo non supportato"}, status=405)
