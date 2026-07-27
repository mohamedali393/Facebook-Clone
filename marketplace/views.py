from django.shortcuts import render, redirect, get_object_or_404
from .models import MarketplaceItem, MarketplaceImage
from django.contrib.auth.decorators import login_required
from .forms import MarketplaceItemForm
from django.contrib import messages
from django.http import HttpResponseForbidden

# Create your views here.

@login_required(login_url='login')
def marketPlace(request):
    marketplaces = MarketplaceItem.objects.all()

    context = {
        'marketplaces': marketplaces,
    }
    return render(request,'marketplace/marketplaces.html',context)


@login_required(login_url='login')
def create_market_place(request):
    if request.method == 'POST':
        form = MarketplaceItemForm(request.POST,request.FILES)
        if form.is_valid():
            images = request.FILES.getlist("images")

            if not images:
                messages.error(request, "Please upload at least one image.")
                return render(request, "marketplace/create-market-place.html", {
                    "form": form,
                })
            
            marketplace = form.save(commit=False)
            marketplace.seller = request.user
            marketplace.save()
            for image in images:
                MarketplaceImage.objects.create(
                    image=image,
                    item=marketplace
                )
            messages.success(request,'Markeplace item was created successfully')
            return redirect('marketplaces')
            
    else:
        form = MarketplaceItemForm()

    context = {
        'form': form,
    }
    return render(request,'marketplace/create-market-place.html',context)



@login_required(login_url='login')
def marketplace_detail(request,pk):
    marketplace = get_object_or_404(MarketplaceItem,pk=pk)

    context = {
        'marketplace': marketplace,
    }
    return render(request,'marketplace/marketplace.html',context)



@login_required(login_url='login')
def update_market_place(request,pk):
    marketplace = get_object_or_404(MarketplaceItem,pk=pk)
    if marketplace.seller != request.user:
        return HttpResponseForbidden('Your don\'t Have permission to get access')
    
    if request.method == 'POST':
        form = MarketplaceItemForm(request.POST,request.FILES,instance=marketplace)
        if form.is_valid():
            form.save()
            messages.success(request,'Marketplace was updated successfully')
            return redirect('marketplaces')
        
    else:
        form = MarketplaceItemForm(instance=marketplace)

    context = {
        'object': marketplace,
        'form': form,
    }
    return render(request,'create.html',context)



@login_required(login_url='login')
def delete_marketplace(request,pk):
    marketplace = get_object_or_404(MarketplaceItem,pk=pk)
    if marketplace.seller != request.user:
            return HttpResponseForbidden('Your don\'t Have permission to get access')

    if request.method == 'POST':
        marketplace.delete()
        messages.success(request,'Marketplace was deleted successfully')
        return redirect('marketplaces')

    context = {
        'object': marketplace,
    }
    return render(request,'delete.html',context)


@login_required(login_url='login')
def my_marketplace_items(request):
    items = MarketplaceItem.objects.filter(
        seller=request.user
    )

    return render(
        request,
        'marketplace/marketplaces.html',
        {'items': items}
    )