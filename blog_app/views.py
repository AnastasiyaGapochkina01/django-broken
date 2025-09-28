from django.shortcuts import render, get_object_or_404
from django.views import generic
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from .models import Post, AboutPage

class PostList(generic.ListView):
    model = Post
    template_name = 'blog_app/index.html'
    context_object_name = 'posts'
    paginate_by = 5
    
    def get_queryset(self):
        return Post.objects.filter(is_published=True).order_by('-created_date')

class PostDetail(generic.DetailView):
    model = Post
    template_name = 'blog_app/post_detail.html'
    context_object_name = 'post'
    
    def get_queryset(self):
        return Post.objects.filter(is_published=True)

class AboutPageView(generic.DetailView):
    model = AboutPage
    template_name = 'blog_app/about.html'
    
    def get_object(self):
        return get_object_or_404(AboutPage, pk=1)
