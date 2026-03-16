from django.shortcuts import render, redirect, get_object_or_404
from django.core.mail import send_mail
from django.contrib import messages
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from .models import Item, ClaimRequest
from .forms import ReportItemForm, ClaimRequestForm

def home(request):
    return render(request, 'myapp/home.html')

def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful. Welcome!')
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'myapp/register.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'You are now logged in as {username}.')
                return redirect('dashboard')
            else:
                messages.error(request, 'Invalid username or password.')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = AuthenticationForm()
    return render(request, 'myapp/login.html', {'form': form})

def logout_view(request):
    logout(request)
    messages.info(request, 'You have successfully logged out.')
    return redirect('home')

@login_required(login_url='login')
def dashboard(request):
    total_lost = Item.objects.filter(item_type='Lost').count()
    total_found = Item.objects.filter(item_type='Found').count()
    total_claimed = Item.objects.filter(status='Claimed').count()
    unresolved = Item.objects.exclude(status='Resolved').count()
    
    recent_items = Item.objects.order_by('-created_at')[:5]
    
    context = {
        'total_lost': total_lost,
        'total_found': total_found,
        'total_claimed': total_claimed,
        'unresolved': unresolved,
        'recent_items': recent_items,
    }
    return render(request, 'myapp/dashboard.html', context)

@login_required(login_url='login')
def report_lost(request):
    if request.method == 'POST':
        form = ReportItemForm(request.POST)
        if form.is_valid():
            item = form.save(commit=False)
            item.item_type = 'Lost'
            item.save()
            messages.success(request, 'Lost item reported successfully!')
            return redirect('dashboard')
    else:
        form = ReportItemForm()
    return render(request, 'myapp/report_lost.html', {'form': form})

@login_required(login_url='login')
def report_found(request):
    if request.method == 'POST':
        form = ReportItemForm(request.POST)
        if form.is_valid():
            item = form.save(commit=False)
            item.item_type = 'Found'
            item.save()
            messages.success(request, 'Found item reported successfully!')
            return redirect('dashboard')
    else:
        form = ReportItemForm()
    return render(request, 'myapp/report_found.html', {'form': form})

def item_list(request):
    items = Item.objects.all().order_by('-created_at')
    
    # Search and filtration logic
    query = request.GET.get('q')
    item_type = request.GET.get('type')
    status = request.GET.get('status')
    
    if query:
        items = items.filter(title__icontains=query) | items.filter(location__icontains=query) | items.filter(category__icontains=query)
    
    if item_type:
        items = items.filter(item_type=item_type)
        
    if status:
        items = items.filter(status=status)
        
    return render(request, 'myapp/item_list.html', {'items': items, 'query': query, 'item_type': item_type, 'status': status})

def item_detail(request, item_id):
    item = get_object_or_404(Item, id=item_id)
    return render(request, 'myapp/item_detail.html', {'item': item})

@login_required(login_url='login')
def claim_item(request, item_id):
    item = get_object_or_404(Item, id=item_id)
    
    if request.method == 'POST':
        form = ClaimRequestForm(request.POST)
        if form.is_valid():
            claim = form.save(commit=False)
            claim.item = item
            claim.save()
            
            # Send Email Notification
            subject = f"New Claim Request for: {item.title}"
            message = f"Hello {item.contact_name},\n\nA new claim request has been submitted for your item '{item.title}'.\n\nClaimant Name: {claim.claimant_name}\nClaimant Email: {claim.claimant_email}\nMessage:\n{claim.message}\n\nPlease review this claim carefully.\n\nBest,\nLost & Found Hub Team"
            
            send_mail(
                subject,
                message,
                from_email=None, # Uses DEFAULT_FROM_EMAIL from settings
                recipient_list=[item.contact_email], # Sends to the person who reported it
                fail_silently=False,
            )
            
            messages.success(request, 'Claim request submitted and notification sent successfully!')
            return redirect('item_detail', item_id=item.id)
    else:
        form = ClaimRequestForm()
        
    return render(request, 'myapp/claim_item.html', {'item': item, 'form': form})
