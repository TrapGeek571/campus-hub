from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import LostItem, FoundItem
from .forms import LostItemForm, FoundItemForm

@login_required
def lostfound_home(request):
    lost_items = LostItem.objects.filter(is_found=False).order_by('-created_at')
    found_items = FoundItem.objects.filter(is_returned=False).order_by('-created_at')
    return render(request, 'lostfound/home.html', {
        'lost_items': lost_items,
        'found_items': found_items,
    })

@login_required
def post_lost(request):
    if request.method == 'POST':
        form = LostItemForm(request.POST, request.FILES)
        if form.is_valid():
            lost_item = form.save(commit=False)
            lost_item.posted_by = request.user
            lost_item.save()
            messages.success(request, 'Lost item reported.')
            return redirect('lostfound_home')
    else:
        form = LostItemForm()
    return render(request, 'lostfound/lost_form.html', {'form': form, 'action': 'Report Lost'})

@login_required
def post_found(request):
    if request.method == 'POST':
        form = FoundItemForm(request.POST, request.FILES)
        if form.is_valid():
            found_item = form.save(commit=False)
            found_item.posted_by = request.user
            found_item.save()
            messages.success(request, 'Found item posted.')
            return redirect('lostfound_home')
    else:
        form = FoundItemForm()
    return render(request, 'lostfound/found_form.html', {'form': form, 'action': 'Report Found'})

@login_required
def mark_lost_found(request, pk):
    lost_item = get_object_or_404(LostItem, pk=pk, posted_by=request.user, is_found=False)
    lost_item.is_found = True
    lost_item.found_by = request.user
    lost_item.save()
    messages.success(request, 'Marked as found.')
    return redirect('lostfound_home')

@login_required
def mark_found_returned(request, pk):
    found_item = get_object_or_404(FoundItem, pk=pk, posted_by=request.user, is_returned=False)
    found_item.is_returned = True
    found_item.returned_to = request.user
    found_item.save()
    messages.success(request, 'Marked as returned.')
    return redirect('lostfound_home')

@login_required
def delete_lost(request, pk):
    lost_item = get_object_or_404(LostItem, pk=pk, posted_by=request.user)
    lost_item.delete()
    messages.success(request, 'Lost item deleted.')
    return redirect('lostfound_home')

@login_required
def delete_found(request, pk):
    found_item = get_object_or_404(FoundItem, pk=pk, posted_by=request.user)
    found_item.delete()
    messages.success(request, 'Found item deleted.')
    return redirect('lostfound_home')
