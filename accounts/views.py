from django.shortcuts import render, redirect, get_object_or_404
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from django.contrib import messages
from .models import Account, Profile, FriendRequest, Photo
from django.db.models import Q
from django.db import transaction
from django.http import HttpResponseForbidden
from posts.models import Post
from notifications.models import Notification
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from .forms import ProfileForm, PhotoForm
from posts.forms import SharePostForm

# Create your views here.

def loginUser(request):
    next = request.GET.get('next')
    if request.method == 'POST':
        email_or_username = request.POST.get('username')
        password = request.POST.get('password')
        username = None

        if '@' in email_or_username:
            try:
                validate_email(email_or_username)
            except ValidationError:
                messages.error(request,'Invalid Email')
                return redirect('login')

            email = email_or_username
            if not Account.objects.filter(email=email).exists():
                messages.error(request,'Wrong Email or password')
                return redirect('login')
            
            user = Account.objects.filter(email=email).first()
            username = user.username

        else:
            username = email_or_username

        user = authenticate(request,username=username,password=password)

        if not user:
            messages.error(request,'Wrong Username or password')
            return redirect('login')

        login(request,user)
        messages.success(request,'User successfully logged in')
        return redirect(next) if next else redirect('index')
    
    return render(request,'accounts/login.html')


def register(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        passwordConfirm = request.POST.get('passwordConfirm')

        if Account.objects.filter(username=username).exists():
            messages.error(request,'A user with that username is exist')
            return redirect('register')

        if Account.objects.filter(email=email).exists():
            messages.error(request,'That Email is registered')
            return redirect('register')

        if password != passwordConfirm:
            messages.error(request,'Passwords Don\'t Match')
            return redirect('register')

        user = Account.objects.create_user(
            first_name=first_name,
            last_name=last_name,
            username=username,
            email=email,
            password=password
        )
        messages.success(request,'Account was created successfully for that user')
        return redirect('login')
    
    return render(request,'accounts/register.html')


@login_required(login_url='login')
def logoutUser(request):
    logout(request)
    messages.success(request,'User successfully Logged Out')
    return redirect('login')




@login_required(login_url='login')
def user_account(request):
    user = request.user
    profile = user.profile
    friends = profile.user.friends.all()
    posts = Post.objects.filter(user=profile.user)
    share_form = SharePostForm()
    photos = Photo.objects.filter(user=request.user)


    context = {
        'profile': profile,
        'posts': posts,
        'share_form': share_form,
        'sub_friends': friends[:4],
        'friends': friends[:6],
        'photos': photos[:6],
    }
    return render(request,'accounts/profile.html',context)


@login_required(login_url='login')
def profile(request,pk):
    profile = get_object_or_404(Profile,pk=pk)
    friends = profile.user.friends.all()
    posts = Post.objects.none()
    if request.user in profile.user.friends.all(): 
        photos = Photo.objects.filter(user=profile.user)
    else:
        photos = Photo.objects.none()
    friend_request = FriendRequest.objects.filter(
        sender=profile.user,
        receiver=request.user
    ).first()

    if request.user in profile.user.friends.all():
        posts = Post.objects.filter(
            Q(user__profile=profile)
        )
    share_form = SharePostForm()

    receiver = profile.user

    friend_request_sent = FriendRequest.objects.filter(
        sender=request.user,
        receiver=receiver
    ).exists()

    friend_request_received = FriendRequest.objects.filter(
        sender=receiver,
        receiver=request.user
    ).exists()

    is_friend = request.user.friends.filter(id=receiver.id).exists()

    context = {
        'profile': profile,
        'posts': posts,
        'share_form': share_form,
        'sub_friends': friends[:4],
        'friends': friends[:6],
        'is_friend': is_friend,
        'photos': photos[:6],
        'friend_request_sent': friend_request_sent,
        'friend_request_received': friend_request_received,
        'friend_request': friend_request,
    }
    return render(request,'accounts/profile.html',context)
    


@login_required(login_url='login')
def update_profile(request):
    user = request.user
    profile = user.profile
    posts = Post.objects.filter(user=profile.user)

    if request.method == 'POST':
        form = ProfileForm(request.POST,request.FILES,instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request,'Your Profile was updated successfully')
            return redirect('account')

    else :
        form = ProfileForm(instance=profile)

    context = {
        'object': profile,
        'form': form,
        'posts': posts,
    }
    return render(request,'create.html',context)


@login_required(login_url='login')
def search(request):
    query = request.GET.get('query')
    if query:
        profiles = Profile.objects.filter(
            Q(user__first_name__icontains=query) |
            Q(user__last_name__icontains=query) |
            Q(user__username__icontains=query) |
            Q(user__profile__city=query) |
            Q(user__profile__country=query)
        )
    else:
        profiles = Profile.objects.all()

    context = {
        'profiles': profiles,
    }
    return render(request,'accounts/search.html',context)



@login_required(login_url='login')
def send_friend_request(request,pk):
    if request.method != 'POST':
        return redirect('index')
    
    receiver = get_object_or_404(Account,pk=pk)
    if receiver == request.user:
        messages.error(request,'You can\'t Send Friend request to your self')
        return redirect(receiver.profile.get_url)

    if FriendRequest.objects.filter(Q(sender=request.user,receiver=receiver) | Q(sender=receiver,receiver=request.user)).exists():
        messages.error(request,'Request was already found')
        return redirect(receiver.profile.get_url)

    if request.user in receiver.friends.all():
        messages.error(request,'Your are already friends')
        return redirect(receiver.profile.get_url)


    friend_request = FriendRequest.objects.create(
        receiver=receiver,
        sender=request.user
    )
    Notification.objects.create(
        sender=request.user,
        receiver=receiver,
        friend_request=friend_request,
        notification_type=Notification.FRIEND_REQUEST
    )
    messages.success(request,'Your Friend request was sent successfully')
    return redirect(receiver.profile.get_url)



@login_required(login_url='login')
def accept_friend_request(request,pk):
    req = get_object_or_404(FriendRequest,pk=pk)

    if req.receiver != request.user:
        return HttpResponseForbidden('You don\'t Have Permission to get access')

    req.receiver.friends.add(req.sender)
    with transaction.atomic():
        Notification.objects.create(
            sender=req.receiver,
            receiver=req.sender,
            notification_type=Notification.ACCEPT_FRIEND_REQUEST
        )
        req.delete()

    messages.success(request,'Your are friend\'s now')
    return redirect(req.sender.profile.get_url)



@login_required(login_url='login')
def reject_friend_request(request,pk):
    req = get_object_or_404(FriendRequest,pk=pk)

    if req.receiver != request.user:
        return HttpResponseForbidden('You don\'t Have Permission to get access')

    req.delete()
    messages.success(request,'Your successfully rejected that friend request')
    return redirect('notifications')


@login_required(login_url='login')
def photo_list(request):
    photos = Photo.objects.filter(user=request.user)

    context = {
        'photos': photos,
    }
    return render(request,'accounts/photos.html',context)



@login_required(login_url='login')
def create_photo(request):
    if request.method == 'POST':
        form = PhotoForm(request.POST,request.FILES)
        if form.is_valid():
            photo = form.save(commit=False)
            photo.user = request.user
            photo.save()
            messages.success(request,'Photo was created successfully')
            return redirect('photos')
    else:
        form = PhotoForm()

    context = {
        'form': form,
    }
    return render(request,'create.html',context)



@login_required(login_url='login')
def friends_page(request):
    friends = request.user.friends.all()

    context = {
        'friends': friends,
    }
    return render(request,'accounts/friends.html',context)