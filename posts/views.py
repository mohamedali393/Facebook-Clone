from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import PostForm, CommentForm, SharePostForm
from .models import Post, Comment, Story
from notifications.models import Notification
from django.contrib import messages
from django.views import View
from groups.models import Group
from django.urls import reverse
from django.views.generic.edit import UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from datetime import datetime
from django.db.models import Q
from contact.models import Thread

# Create your views here.


@login_required(login_url='login')
def index(request):
    posts = Post.objects.filter(
        Q(user=request.user) |
        Q(user__friends=request.user)
    )
    stories = Story.objects.filter(expires_at__gte=datetime.now())
    threads = Thread.objects.filter(Q(sender=request.user) | Q(receiver=request.user))
    has_threads = len(threads) > 0
    connections = request.user.friends.order_by('-created_at').all()[:3]
    share_form = SharePostForm()
    groups = Group.objects.filter(owner=request.user)
    if request.method == 'POST':
        image = request.FILES.get('image')
        form = PostForm(request.POST,request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.image = image
            post.save()
            messages.success(request,'Post was created successfully')
            return redirect('index')
    else:
        form = PostForm()

    context = {
        'form': form,
        'posts': posts,
        'share_form': share_form,
        'stories': stories,
        'connections': connections,
        'threads': threads,
        'has_threads': has_threads,
        'groups': groups[:6],
    }
    return render(request,'posts/index.html',context)


@login_required(login_url='login')
def like_post(request,pk):
    if request.method == 'POST':
        next = request.POST.get('next')
        post = get_object_or_404(Post,pk=pk)
        is_like = False
        for like in post.likes.all():
            if like == request.user:
                is_like = True
                break


        if is_like:
            post.likes.remove(request.user)

        else:
            post.likes.add(request.user)

        if post.user != request.user:
            Notification.objects.create(
                sender=request.user,
                receiver=post.user,
                post=post,
                notification_type=Notification.LIKE
            )

        return redirect(next or 'index')

    return redirect('index')



@login_required(login_url='login')
def post_details(request,pk):
    post = get_object_or_404(Post,pk=pk)
    groups = Group.objects.filter(owner=request.user)
    threads = Thread.objects.filter(Q(sender=request.user) | Q(receiver=request.user))
    has_threads = len(threads) > 0
    connections = request.user.friends.order_by('-created_at').all()[:3]
    if request.method == 'POST':
        form = CommentForm(request.POST,request.FILES)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.user = request.user
            comment.save()
            messages.success(request,'Your Comment was submitted successfully')
            if post.user != request.user:
                Notification.objects.create(
                    sender=request.user,
                    receiver=post.user,
                    post=post,
                    notification_type=Notification.COMMENT
                )
            return redirect(post.get_url)
    else:
        form = CommentForm()

    context = {
        'post': post,
        'form': form,
        'has_threads': has_threads,
        'threads': threads,
        'connections': connections,
        'groups': groups[:6],
    }
    return render(request,'posts/post-detail.html',context)



class LikeCommentView(LoginRequiredMixin,View):
    def post(self,request,pk,*args,**kwargs):
        next = request.POST.get('next')
        comment = get_object_or_404(Comment,pk=pk)
        is_like = False
        for like in comment.likes.all():
            if like == request.user:
                is_like = True
                break


        if is_like:
            comment.likes.remove(request.user)

        else:
            comment.likes.add(request.user)
        if comment.user != request.user:
            Notification.objects.create(
                sender=request.user,
                receiver=comment.user,
                comment=comment,
                notification_type=Notification.LIKE
            )

        return redirect(next or 'index')



class SharePostView(LoginRequiredMixin,View):
    def post(self,request,pk,*args,**kwargs):
        post = get_object_or_404(Post,pk=pk)
        form = SharePostForm(request.POST)
        if form.is_valid():
            content = form.cleaned_data.get('content')
            p = Post.objects.create(
                shared_post=post,
                content=content,
                user=request.user,
            )
            messages.success(request,'Your Post was submitted successfully')
            if request.user != post.user:
                Notification.objects.create(
                    sender=request.user,
                    receiver=post.user,
                    post=post,
                    notification_type=Notification.SHARE
                )
            return redirect('index')

        return redirect('index')



class UpdatePostView(LoginRequiredMixin,UserPassesTestMixin,UpdateView):
    model = Post
    fields = ['content']
    template_name = 'create.html'

    def test_func(self):
        obj = self.get_object()
        return obj.user == self.request.user

    def get_success_url(self):
        return reverse('index')


class DeletePostView(LoginRequiredMixin,UserPassesTestMixin,DeleteView):
    model = Post
    template_name = 'delete.html'

    def test_func(self):
        return self.get_object().user == self.request.user

    def get_success_url(self):
        return reverse('index')


class CreateStoryView(LoginRequiredMixin,View):
    def post(self,request,*args,**kwargs):
        image = request.FILES.get('image')
        if not image:
            return redirect('index')
        story = Story.objects.create(
            image=image,
            user=request.user
        )
        return redirect('index')



class UpdateCommentView(LoginRequiredMixin,UserPassesTestMixin,UpdateView):
    model = Comment
    fields = ['content']
    template_name = 'create.html'

    def test_func(self):
        return self.get_object().user == self.request.user

    def get_success_url(self):
        return reverse('post-detail',args=[self.get_object().post.id])



class DeleteCommentView(LoginRequiredMixin,UserPassesTestMixin,DeleteView):
    model = Comment
    template_name = 'delete.html'

    def test_func(self):
        return self.get_object().user == self.request.user

    def get_success_url(self):
        return reverse('post-detail',args=[self.get_object().post.id])