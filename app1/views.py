from django.shortcuts import render
from .models import post

def posts_list(request):
    posts=post.objects.all()
    return render(request,"app1/posts_list.html",{'posts':posts})
# Create your views here.
