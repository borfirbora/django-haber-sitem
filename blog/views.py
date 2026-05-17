from django.shortcuts import render, get_object_or_404
from django.http import HttpRequest, HttpResponse
from .models import Post

def listele(request):
    posts = Post.objects.all()
    context = {
        'yazilar': posts,
    }
    return render(request,'blog/listele.html',context)

def detay(request: HttpRequest, pk):
    post = get_object_or_404(Post,pk=pk)
    context = {
        'yazi': post,
    }
    return render(request,'blog/detay.html',context)