from django.shortcuts import render, get_object_or_404, redirect
from .models import Thread, Message
from accounts.models import Account
from django.contrib import messages
from django.db.models import Q
from .forms import MessageForm
from marketplace.models import MarketplaceItem
from django.contrib.auth.decorators import login_required

# Create your views here.

@login_required(login_url='login')
def create_thread(request,pk):
    receiver = get_object_or_404(Account,pk=pk)
    if not (request.user in receiver.friends.all()):
        messages.error(request,'You can send messages for friends only')
        return redirect('index')
     
    if receiver == request.user:
        messages.error(request,'You Can\'t Send a message to your self')
        return redirect('index')

    thread = None

    if Thread.objects.filter(receiver=receiver,sender=request.user,marketplace=None).exists():
        thread = Thread.objects.filter(receiver=receiver,sender=request.user,marketplace=None).first()

    elif Thread.objects.filter(receiver=request.user,sender=receiver,marketplace=None).exists():
        thread = Thread.objects.filter(receiver=request.user,sender=receiver,marketplace=None).first()

    else:
        thread = Thread.objects.create(
            sender=request.user,
            receiver=receiver,
            marketplace=None
        )

    return redirect('thread',pk=thread.pk)



@login_required(login_url='login')
def create_thread_marketplace(request,pk):
    marketplace = get_object_or_404(MarketplaceItem,pk=pk)
    if marketplace.seller == request.user:
        messages.error(request,'You can\'t Send message to your self')
        return redirect('marketplaces')

    thread = Thread.objects.filter(sender=request.user,receiver=marketplace.seller,marketplace=marketplace).first()

    if not thread:
        thread = Thread.objects.filter(receiver=request.user,sender=marketplace.seller,marketplace=marketplace).first()

    if not thread:
        thread = Thread.objects.create(
            sender=request.user,
            receiver=marketplace.seller,
            marketplace=marketplace
        )

    return redirect('thread',pk=thread.pk)



@login_required(login_url='login')
def thread_details(request,pk):
    thread = get_object_or_404(Thread,pk=pk)
    receiver = None
    if thread.sender == request.user:
        receiver = thread.receiver
    else:
        receiver = thread.sender
    contact_messages = Message.objects.filter(thread=thread)
    if request.method == 'POST':
        form = MessageForm(request.POST,request.FILES)
        if form.is_valid():
            message = form.save(commit=False)
            message.sender = request.user
            message.receiver = receiver
            message.thread = thread
            message.save()
            return redirect('thread',pk=pk)
    else:
        form = MessageForm()

    context = {
        'contact_messages': contact_messages,
        'form': form,
        'thread': thread,
        'receiver': receiver,
    }
    return render(request,'contact/thread.html',context)


@login_required(login_url='login')
def threads_page(request):
    threads = Thread.objects.filter(
        Q(sender=request.user) | Q(receiver=request.user),
        marketplace=None
    )

    context = {
        'threads': threads,
    }
    return render(request,'contact/threads.html',context)