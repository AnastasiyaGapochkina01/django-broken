from django.urls import path
from . import views

urlpatterns = [
    path('', views.PostList.as_view(), name='index'),
    path('post/<slug:slug>/', views.PostDetail.as_view(), name='post_detail'),
    path('about/', views.AboutPageView.as_view(), name='about'),
]
