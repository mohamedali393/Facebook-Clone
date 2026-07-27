from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Notification
from django.http import HttpResponseForbidden

# Create your views here.

@login_required(login_url='login')
def notifications_page(request):
    notifications = Notification.objects.filter(receiver=request.user,is_read=False)

    context = {
        'notifications': notifications,
    }
    return render(request,'notifications/notifications.html',context)


@login_required(login_url='login')
def notification_redirect(request, pk):
    notification = get_object_or_404(Notification, pk=pk)

    if notification.receiver != request.user:
        return HttpResponseForbidden("You don't have permission.")

    notification.is_read = True
    notification.save(update_fields=['is_read'])

    if notification.notification_type == Notification.FRIEND_REQUEST and notification.friend_request:
        return redirect(notification.friend_request.sender.profile.get_url)

    if notification.notification_type == Notification.ACCEPT_FRIEND_REQUEST:
        return redirect(notification.sender.profile.get_url)

    if notification.notification_type == Notification.SHARE and notification.post:
        return redirect(notification.post.get_url)

    if notification.comment:
        return redirect(notification.comment.post.get_url)

    if notification.post:
        return redirect(notification.post.get_url)

    if notification.group_request:
        return redirect('group-requests',pk=notification.group_request.group.pk)

    return redirect('index')