from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import GroupRequest, Group, GroupPost, CommentGroup
from .forms import GroupForm, GroupPostForm, CommentGroupForm
from django.contrib import messages
from django.http import HttpResponseForbidden
from notifications.models import Notification

# Create your views here.

@login_required(login_url='login')
def group_list(request):
    groups = Group.objects.all()
    for group in groups:
        group.has_sent_request = group.has_sent_request(request.user)

    context = {
        'groups': groups,
    }
    return render(request,'groups/groups.html',context)


@login_required(login_url='login')
def create_group(request):
    if request.method == 'POST':
        form = GroupForm(request.POST,request.FILES)
        if form.is_valid():
            group = form.save(commit=False)
            group.owner = request.user
            group.save()
            messages.success(request,'Group was created successfully')
            return redirect('groups')
    else:
        form = GroupForm()

    context = {
        'form': form
    }
    return render(request,'create.html',context)


@login_required(login_url='login')
def group_detail(request,pk):
    group = get_object_or_404(Group,pk=pk)
    posts = GroupPost.objects.filter(group=group)
    if not (request.user in group.members.all() or group.owner == request.user):
        return HttpResponseForbidden('You are not a member')

    if request.method == 'POST':
        form = GroupPostForm(request.POST,request.FILES)
        if form.is_valid():
            message = form.save(commit=False)
            message.user = request.user
            message.group = group
            message.save()
            messages.success(request,'Message was created successfully')
            return redirect(group.get_url)
    else:
        form = GroupPostForm()

    context = {
        'group': group,
        'form': form,
        'posts': posts,
    }
    return render(request,'groups/group.html',context)



@login_required(login_url='login')
def edit_group(request,pk):
    group = get_object_or_404(Group,pk=pk)
    if request.method == 'POST':
        form = GroupForm(request.POST,request.FILES,instance=group)
        if form.is_valid():
            form.save()
            messages.success(request,'Group was updated successfully')
            return redirect('group',pk=pk)
    else:
        form = GroupForm(instance=group)

    context = {
        'object': group,
        'form': form,
    }
    return render(request,'create.html',context)



@login_required(login_url='login')
def group_requests(request,pk):
    group = get_object_or_404(Group,pk=pk)
    group_requests = GroupRequest.objects.filter(group=group)

    context = {
        'group_requests': group_requests,
    }
    return render(request,'groups/group-requests.html',context)



@login_required(login_url='login')
def join_group(request,pk):
    group = get_object_or_404(Group,pk=pk)
    if group.owner == request.user:
        messages.error(request,'You can\'t join your own group')
        return redirect('groups')

    if group.members.filter(pk=request.user.pk).exists():
        messages.error(request,'You are already a member of that group')
        return redirect('groups')

    if group.is_private:
        if GroupRequest.objects.filter(group=group,user=request.user).exists():
            messages.error(request,'Your already sent join request')
            return redirect('groups')

        req = GroupRequest.objects.create(
            group=group,
            user=request.user
        )
        if group.owner != request.user:
            Notification.objects.create(
                sender=request.user,
                receiver=group.owner,
                group_request=req,
                notification_type=Notification.GROUP_REQUEST
            )

        messages.success(request,'Joining request was sent to the owner of that group successfully')
        return redirect('groups')


    group.members.add(request.user)
    messages.success(request,'User Successfully Joined that group')
    return redirect('groups')




@login_required(login_url='login')
def leave_group(request,pk):
    group = get_object_or_404(Group,pk=pk)

    if group.members.filter(pk=request.user.pk).exists():
        group.members.remove(request.user)
        messages.success(request,'You successfully left that group')
        return redirect('groups')

    return redirect('groups')



@login_required(login_url='login')
def accept_join_request(request,pk):
    req = get_object_or_404(GroupRequest,pk=pk)
    group = req.group
    if group.owner != request.user:
        return HttpResponseForbidden('You don\'t Have permission to get access')
    group.members.add(req.user)
    if group.owner != request.user:
        Notification.objects.create(
            sender=group.owner,
            receiver=req.user,
            notification_type=Notification.ACCEPT_GROUP_REQUEST
        )
    req.delete()
    messages.success(request,'Request was accepted successfully')
    return redirect('group-requests',pk=group.pk)



@login_required(login_url='login')
def reject_join_request(request,pk):
    req = get_object_or_404(GroupRequest,pk=pk)
    group = req.group
    if group.owner != request.user:
        return HttpResponseForbidden('You don\'t Have permission to get access')
    req.delete()
    messages.success(request,'Request was rejected successfully')
    return redirect('group-requests',pk=group.pk)




@login_required(login_url='login')
def group_post_detail(request,pk):
    post = get_object_or_404(GroupPost,pk=pk)
    comments = CommentGroup.objects.filter(post=post)
    if not (request.user in post.group.members.all() or post.group.owner == request.user):
        return HttpResponseForbidden('You don\'t Have permission to get access')
    
    if request.method == 'POST':
        form = CommentGroupForm(request.POST,request.FILES)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.user = request.user
            comment.save()
            messages.success(request,'Your Comment was submitted successfully')
            return redirect(post.get_url)
    else:
        form = CommentGroupForm()

    context = {
        'post': post,
        'form': form,
        'comments': comments,
    }
    return render(request,'groups/post-group-detail.html',context)




@login_required(login_url='login')
def like_post_group(request,pk):
    if request.method == 'POST':
        next = request.POST.get('next')
        post = get_object_or_404(GroupPost,pk=pk)
        if not (request.user in post.group.members.all() or post.grouo.owner == request.user):
            messages.error(request,'You\'re not a member')
            return redirect('index')

        is_like = False
        for like in post.likes.all():
            if request.user == like:
                is_like = True
                break


        if is_like:
            post.likes.remove(request.user)

        else:
            post.likes.add(request.user)

        return redirect(next or 'index')

    return redirect('index')