from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Item
from .forms import ItemForm

def home(request):
    if request.user.is_authenticated:
        # logged-in users see the marketplace list directly
        return item_list(request)
    else:
        return render(request, 'landing.html')

@login_required
def item_list(request):
    items = Item.objects.filter(is_sold=False).order_by('-created_at')
    query = request.GET.get('q', '')
    if query:
        items = items.filter(title__icontains=query) | items.filter(description__icontains=query)
    return render(request, 'marketplace/item_list.html', {'items': items, 'query': query})

@login_required
def item_detail(request, pk):
    item = get_object_or_404(Item, pk=pk)
    return render(request, 'marketplace/item_detail.html', {'item': item})

@login_required
def item_create(request):
    if request.method == 'POST':
        form = ItemForm(request.POST, request.FILES)
        if form.is_valid():
            item = form.save(commit=False)
            item.seller = request.user
            item.save()
            messages.success(request, 'Item listed successfully!')
            return redirect('item_detail', pk=item.pk)
    else:
        form = ItemForm()
    return render(request, 'marketplace/item_form.html', {'form': form, 'action': 'Create'})

@login_required
def item_update(request, pk):
    item = get_object_or_404(Item, pk=pk, seller=request.user, is_sold=False)
    if request.method == 'POST':
        form = ItemForm(request.POST, request.FILES, instance=item)
        if form.is_valid():
            form.save()
            messages.success(request, 'Item updated.')
            return redirect('item_detail', pk=item.pk)
    else:
        form = ItemForm(instance=item)
    return render(request, 'marketplace/item_form.html', {'form': form, 'action': 'Edit'})

@login_required
def item_delete(request, pk):
    item = get_object_or_404(Item, pk=pk, seller=request.user)
    if request.method == 'POST':
        item.delete()
        messages.success(request, 'Item deleted.')
        return redirect('item_list')
    return render(request, 'marketplace/item_confirm_delete.html', {'item': item})

@login_required
def buy_item(request, pk):
    item = get_object_or_404(Item, pk=pk, is_sold=False)
    if item.seller == request.user:
        messages.error(request, "You can't buy your own item.")
        return redirect('item_detail', pk=pk)
    item.is_sold = True
    item.buyer = request.user
    item.save()
    messages.success(request, f"You bought {item.title}!")
    return redirect('item_detail', pk=pk)
