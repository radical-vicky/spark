from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate
from django.contrib import messages
from django.db.models import Q, Count
from django.http import JsonResponse
from django.core.paginator import Paginator
from django.utils import timezone
import json
from django.contrib.auth.models import User  # Add this import
from django.db.models import Max, Sum  # Make sure Sum is imported

from .models import Performer, County, Town, LiveStream, Booking, Review, Service, Message
from .forms import (
    CustomUserCreationForm, PerformerRegistrationForm, LiveStreamForm,
    BookingForm, MessageForm, SearchForm
)

# ==================== PUBLIC PAGES ====================

def home(request):
    """Home page view"""
    # Statistics
    total_performers = Performer.objects.count()
    live_performers = Performer.objects.filter(is_live=True).count()
    total_counties = County.objects.count()
    
    # Featured content
    popular_counties = County.objects.filter(is_popular=True)[:6]
    live_streams = LiveStream.objects.filter(is_active=True).select_related('performer')[:6]
    vip_performers = Performer.objects.filter(is_vip=True, is_verified=True)[:8]
    recent_performers = Performer.objects.filter(is_verified=True).order_by('-created_at')[:8]
    
    context = {
        'total_performers': total_performers,
        'live_performers': live_performers,
        'total_counties': total_counties,
        'popular_counties': popular_counties,
        'live_streams': live_streams,
        'vip_performers': vip_performers,
        'recent_performers': recent_performers,
        'all_counties': County.objects.all().order_by('name'),
        'major_towns': Town.objects.all().order_by('name')[:20],
    }
    
    return render(request, 'coreapp/home.html', context)

def about(request):
    """About page"""
    return render(request, 'coreapp/about.html')

def contact(request):
    """Contact page"""
    return render(request, 'coreapp/contact.html')

def terms(request):
    """Terms of service"""
    return render(request, 'coreapp/terms.html')

def privacy(request):
    """Privacy policy"""
    return render(request, 'coreapp/privacy.html')

def faq(request):
    """FAQ page"""
    return render(request, 'coreapp/faq.html')

def safety_guidelines(request):
    """Safety guidelines"""
    return render(request, 'coreapp/safety.html')

def community_guidelines(request):
    """Community guidelines"""
    return render(request, 'coreapp/community_guidelines.html')

def help_center(request):
    """Help center"""
    return render(request, 'coreapp/help.html')

# ==================== AUTHENTICATION ====================

# views.py - Update the register function
def register(request):
    """User registration view"""
    if request.method == 'POST':
        user_form = CustomUserCreationForm(request.POST)
        performer_form = PerformerRegistrationForm(request.POST, request.FILES)  # Add request.FILES
        
        if user_form.is_valid() and performer_form.is_valid():
            # Create user
            user = user_form.save()
            user.refresh_from_db()
            
            # Create performer profile
            performer = performer_form.save(commit=False)
            performer.user = user
            
            # Set default values
            performer.is_verified = False
            performer.is_vip = False
            performer.is_live = False
            performer.services = []  # Initialize empty services list
            
            performer.save()
            
            # Auto login
            username = user_form.cleaned_data.get('username')
            password = user_form.cleaned_data.get('password1')
            user = authenticate(username=username, password=password)
            login(request, user)
            
            messages.success(request, 'Account created successfully!')
            return redirect('profile')
        else:
            # Print form errors for debugging
            print("User form errors:", user_form.errors)
            print("Performer form errors:", performer_form.errors)
    else:
        user_form = CustomUserCreationForm()
        performer_form = PerformerRegistrationForm()
    
    return render(request, 'coreapp/register.html', {
        'user_form': user_form,
        'performer_form': performer_form,
    })


# views.py - Update profile function
#@login_required  # Remove the comment symbol
def profile(request):
    """Complete user profile view for both performers and clients"""
    try:
        performer = Performer.objects.get(user=request.user)
        created = False
    except Performer.DoesNotExist:
        # Create default performer if doesn't exist
        performer = Performer.objects.create(
            user=request.user,
            gender='O',
            age=25,
            phone_number='',
            is_verified=False,
        )
        created = True
    
    # Get user statistics
    bookings_as_client = Booking.objects.filter(client=request.user).order_by('-booking_date')[:10]
    bookings_as_performer = Booking.objects.filter(performer=performer).order_by('-booking_date')[:10]
    all_bookings = list(bookings_as_client) + list(bookings_as_performer)
    
    # Calculate status counts
    status_counts = {
        'pending': len([b for b in all_bookings if b.status == 'pending']),
        'confirmed': len([b for b in all_bookings if b.status == 'confirmed']),
        'completed': len([b for b in all_bookings if b.status == 'completed']),
        'cancelled': len([b for b in all_bookings if b.status == 'cancelled']),
    }
    
    streams = LiveStream.objects.filter(performer=performer).order_by('-start_time')[:10]
    reviews = Review.objects.filter(performer=performer).order_by('-created_at')[:10]
    
    # Calculate average rating
    avg_rating = 0
    if reviews:
        total_rating = sum([review.rating for review in reviews])
        avg_rating = total_rating / len(reviews)
    
    # Calculate earnings
    total_earnings = Booking.objects.filter(
        performer=performer,
        status='completed'
    ).aggregate(Sum('amount'))['amount__sum'] or 0
    
    context = {
        'performer': performer,
        'bookings': all_bookings[:10],
        'bookings_as_client': bookings_as_client,
        'bookings_as_performer': bookings_as_performer,
        'status_counts': status_counts,
        'streams': streams,
        'reviews': reviews,
        'avg_rating': avg_rating,
        'total_earnings': total_earnings,
        'now': timezone.now(),
        'has_complete_profile': bool(performer.phone_number and performer.age and performer.gender and performer.county),
        'county': performer.county,  # Explicitly pass county
        'town': performer.town,      # Explicitly pass town
    }
    
    return render(request, 'coreapp/profile.html', context)


# views.py - Add this function
def get_towns_by_county(request, county_id):
    """API: Get towns for a county"""
    towns = Town.objects.filter(county_id=county_id).values('id', 'name')
    return JsonResponse(list(towns), safe=False)
## views.py - Update edit_profile function
# views.py - edit_profile function
@login_required
def edit_profile(request):
    """Professional edit profile view"""
    try:
        performer = Performer.objects.get(user=request.user)
    except Performer.DoesNotExist:
        performer = Performer.objects.create(user=request.user)
    
    # Get ALL counties for dropdown
    counties = County.objects.all().order_by('-is_popular', 'name')
    
    # Get ALL towns (important!)
    all_towns = Town.objects.all().order_by('name')
    
    if request.method == 'POST':
        form = PerformerRegistrationForm(request.POST, request.FILES, instance=performer)
        
        # Handle services JSON
        services_json = request.POST.get('services_json', '[]')
        try:
            performer.services = json.loads(services_json)
        except:
            performer.services = []
        
        if form.is_valid():
            performer = form.save()
            performer.save()
            
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile')
        else:
            # Debug: print form errors
            print("Form errors:", form.errors)
    else:
        # IMPORTANT: Initialize form with ALL towns queryset
        form = PerformerRegistrationForm(instance=performer)
        form.fields['town'].queryset = all_towns  # Set to ALL towns
    
    # Calculate profile completion
    required_fields = [
        performer.phone_number,
        performer.age,
        performer.gender != 'O',
        performer.profile_image,
        performer.county,
        performer.bio and len(performer.bio) > 50
    ]
    completion_percentage = int((sum(1 for field in required_fields if field) / len(required_fields)) * 100)
    
    context = {
        'form': form,
        'performer': performer,
        'counties': counties,
        'towns': all_towns,  # Pass to template
        'profile_completion_percentage': completion_percentage,
        'is_profile_complete': completion_percentage == 100,
    }
    
    return render(request, 'coreapp/edit_profile.html', context)

@login_required
def account_settings(request):
    """Account settings"""
    return render(request, 'coreapp/account_settings.html')

# ==================== PERFORMERS ====================

def performer_list(request):
    """List all performers with filtering"""
    performers = Performer.objects.filter(is_verified=True).select_related('user', 'county', 'town')
    
    # Apply filters
    form = SearchForm(request.GET)
    if form.is_valid():
        county = form.cleaned_data.get('county')
        town = form.cleaned_data.get('town')
        gender = form.cleaned_data.get('gender')
        min_age = form.cleaned_data.get('min_age')
        max_age = form.cleaned_data.get('max_age')
        is_live = form.cleaned_data.get('is_live')
        is_vip = form.cleaned_data.get('is_vip')
        is_verified = form.cleaned_data.get('is_verified')
        
        if county:
            performers = performers.filter(county=county)
        if town:
            performers = performers.filter(town=town)
        if gender:
            performers = performers.filter(gender=gender)
        if min_age:
            performers = performers.filter(age__gte=min_age)
        if max_age:
            performers = performers.filter(age__lte=max_age)
        if is_live:
            performers = performers.filter(is_live=True)
        if is_vip:
            performers = performers.filter(is_vip=True)
        if is_verified:
            performers = performers.filter(is_verified=True)
    
    # Pagination
    paginator = Paginator(performers, 24)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'form': form,
        'total_performers': performers.count(),
        'popular_counties': County.objects.filter(is_popular=True),
    }
    
    return render(request, 'coreapp/performer_list.html', context)

def performer_search(request):
    """AJAX search for performers"""
    query = request.GET.get('q', '')
    performers = Performer.objects.filter(
        Q(user__username__icontains=query) |
        Q(user__first_name__icontains=query) |
        Q(user__last_name__icontains=query) |
        Q(county__name__icontains=query) |
        Q(town__name__icontains=query)
    ).filter(is_verified=True)[:10]
    
    data = [{
        'username': p.user.username,
        'name': f"{p.user.get_full_name() or p.user.username}",
        'county': p.county.name if p.county else '',
        'town': p.town.name if p.town else '',
        'is_live': p.is_live,
    } for p in performers]
    
    return JsonResponse(data, safe=False)

def performer_detail(request, username):
    """Individual performer profile"""
    performer = get_object_or_404(
        Performer.objects.select_related('user', 'county', 'town'),
        user__username=username
    )
    
    # Related performers from same county
    related_performers = Performer.objects.filter(
        county=performer.county,
        is_verified=True
    ).exclude(id=performer.id)[:6]
    
    # Performer's live streams
    live_streams = LiveStream.objects.filter(
        performer=performer,
        is_active=True
    )[:3]
    
    # Performer's reviews
    reviews = Review.objects.filter(performer=performer).order_by('-created_at')[:10]
    
    # Booking form
    booking_form = BookingForm(initial={'performer': performer.id})
    
    context = {
        'performer': performer,
        'related_performers': related_performers,
        'live_streams': live_streams,
        'reviews': reviews,
        'booking_form': booking_form,
    }
    
    return render(request, 'coreapp/performer_detail.html', context)

def performer_reviews(request, username):
    """All reviews for a performer"""
    performer = get_object_or_404(Performer, user__username=username)
    reviews = Review.objects.filter(performer=performer).order_by('-created_at')
    
    # Pagination
    paginator = Paginator(reviews, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'coreapp/performer_reviews.html', {
        'performer': performer,
        'page_obj': page_obj,
    })

def performer_gallery(request, username):
    """Performer photo gallery"""
    performer = get_object_or_404(Performer, user__username=username)
    # Note: You'll need to create a Gallery model for this
    return render(request, 'coreapp/performer_gallery.html', {'performer': performer})

# ==================== LIVE STREAMING ====================

def live_now(request):
    """All active live streams"""
    streams = LiveStream.objects.filter(is_active=True).select_related('performer')
    
    # Group by county
    streams_by_county = {}
    for stream in streams:
        county_name = stream.performer.county.name if stream.performer.county else 'Other'
        if county_name not in streams_by_county:
            streams_by_county[county_name] = []
        streams_by_county[county_name].append(stream)
    
    context = {
        'streams': streams,
        'streams_by_county': streams_by_county,
        'total_streams': streams.count(),
    }
    
    return render(request, 'coreapp/live_now.html', context)

def featured_streams(request):
    """Featured live streams"""
    streams = LiveStream.objects.filter(
        is_active=True,
        performer__is_vip=True
    ).select_related('performer').order_by('-viewer_count')[:12]
    
    return render(request, 'coreapp/featured_streams.html', {'streams': streams})

@login_required
def go_live(request):
    """Start a live stream"""
    performer = get_object_or_404(Performer, user=request.user)
    
    if request.method == 'POST':
        form = LiveStreamForm(request.POST, request.FILES)
        if form.is_valid():
            stream = form.save(commit=False)
            stream.performer = performer
            stream.is_active = True
            stream.save()
            
            # Update performer status
            performer.is_live = True
            performer.save()
            
            messages.success(request, 'Live stream started successfully!')
            return redirect('live_stream', stream_id=stream.id)
    else:
        form = LiveStreamForm()
    
    context = {
        'form': form,
        'performer': performer,
    }
    
    return render(request, 'coreapp/go_live.html', context)

def live_stream(request, stream_id):
    """View a live stream"""
    stream = get_object_or_404(
        LiveStream.objects.select_related('performer'),
        id=stream_id
    )
    
    # Increment viewer count
    if stream.is_active:
        stream.viewer_count += 1
        stream.save()
    
    context = {
        'stream': stream,
    }
    
    return render(request, 'coreapp/live_stream.html', context)

@login_required
def stream_chat(request, stream_id):
    """Stream chat messages (would use WebSockets in production)"""
    stream = get_object_or_404(LiveStream, id=stream_id)
    # In production, use WebSockets
    return JsonResponse({'status': 'ok'})

@login_required
def end_stream(request, stream_id):
    """End a live stream"""
    stream = get_object_or_404(LiveStream, id=stream_id, performer__user=request.user)
    
    if request.method == 'POST':
        stream.is_active = False
        stream.end_time = timezone.now()
        stream.save()
        
        # Update performer status
        stream.performer.is_live = False
        stream.performer.save()
        
        messages.success(request, 'Stream ended successfully!')
        return redirect('profile')
    
    return render(request, 'coreapp/end_stream.html', {'stream': stream})

# ==================== BOOKINGS ====================

@login_required
def my_bookings(request):
    """User's bookings"""
    performer = get_object_or_404(Performer, user=request.user)
    
    # Bookings as client
    client_bookings = Booking.objects.filter(client=request.user).order_by('-booking_date')
    
    # Bookings as performer
    performer_bookings = Booking.objects.filter(performer=performer).order_by('-booking_date')
    
    context = {
        'client_bookings': client_bookings,
        'performer_bookings': performer_bookings,
    }
    
    return render(request, 'coreapp/my_bookings.html', context)

@login_required
def create_booking(request, performer_id):
    """Create a booking with a performer"""
    performer = get_object_or_404(Performer, id=performer_id)
    
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.client = request.user
            booking.performer = performer
            booking.save()
            
            messages.success(request, 'Booking request sent successfully!')
            return redirect('booking_detail', booking_id=booking.id)
    else:
        form = BookingForm()
    
    context = {
        'form': form,
        'performer': performer,
    }
    
    return render(request, 'coreapp/create_booking.html', context)

@login_required
def booking_detail(request, booking_id):
    """View booking details"""
    booking = get_object_or_404(
        Booking.objects.select_related('client', 'performer', 'performer__user'),
        id=booking_id
    )
    
    # Check permissions
    if request.user not in [booking.client, booking.performer.user]:
        messages.error(request, 'You do not have permission to view this booking.')
        return redirect('home')
    
    context = {
        'booking': booking,
    }
    
    return render(request, 'coreapp/booking_detail.html', context)

@login_required
def cancel_booking(request, booking_id):
    """Cancel a booking"""
    booking = get_object_or_404(Booking, id=booking_id)
    
    # Check permissions
    if request.user not in [booking.client, booking.performer.user]:
        messages.error(request, 'You do not have permission to cancel this booking.')
        return redirect('home')
    
    if request.method == 'POST':
        booking.status = 'cancelled'
        booking.save()
        messages.success(request, 'Booking cancelled successfully!')
        return redirect('booking_detail', booking_id=booking.id)
    
    return render(request, 'coreapp/cancel_booking.html', {'booking': booking})

@login_required
def confirm_booking(request, booking_id):
    """Confirm a booking (performer only)"""
    booking = get_object_or_404(Booking, id=booking_id)
    
    # Check if user is the performer
    if request.user != booking.performer.user:
        messages.error(request, 'Only the performer can confirm bookings.')
        return redirect('home')
    
    if request.method == 'POST':
        booking.status = 'confirmed'
        booking.save()
        messages.success(request, 'Booking confirmed successfully!')
        return redirect('booking_detail', booking_id=booking.id)
    
    return render(request, 'coreapp/confirm_booking.html', {'booking': booking})

@login_required
def complete_booking(request, booking_id):
    """Mark booking as completed"""
    booking = get_object_or_404(Booking, id=booking_id)
    
    # Check if user is the client
    if request.user != booking.client:
        messages.error(request, 'Only the client can mark booking as completed.')
        return redirect('home')
    
    if request.method == 'POST':
        booking.status = 'completed'
        booking.save()
        messages.success(request, 'Booking marked as completed!')
        return redirect('booking_detail', booking_id=booking.id)
    
    return render(request, 'coreapp/complete_booking.html', {'booking': booking})

# ==================== LOCATIONS ====================

def county_list(request):
    """List all counties with performer counts"""
    counties = County.objects.annotate(
        performer_count=Count('performer')
    ).order_by('-performer_count', 'name')
    
    context = {
        'counties': counties,
    }
    
    return render(request, 'coreapp/county_list.html', context)

def county_detail(request, county_code):
    """View performers in a specific county"""
    county = get_object_or_404(County, code=county_code)
    
    performers = Performer.objects.filter(
        county=county,
        is_verified=True
    ).select_related('user', 'town')
    
    towns = Town.objects.filter(county=county).annotate(
        performer_count=Count('performer')
    ).order_by('-performer_count')
    
    context = {
        'county': county,
        'performers': performers,
        'towns': towns,
        'performer_count': performers.count(),
    }
    
    return render(request, 'coreapp/county_detail.html', context)

def county_performers(request, county_code):
    """All performers in a county"""
    county = get_object_or_404(County, code=county_code)
    performers = Performer.objects.filter(county=county, is_verified=True)
    
    # Pagination
    paginator = Paginator(performers, 24)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'coreapp/county_performers.html', {
        'county': county,
        'page_obj': page_obj,
    })

def county_live_streams(request, county_code):
    """Live streams in a county"""
    county = get_object_or_404(County, code=county_code)
    streams = LiveStream.objects.filter(
        is_active=True,
        performer__county=county
    ).select_related('performer')
    
    return render(request, 'coreapp/county_live_streams.html', {
        'county': county,
        'streams': streams,
    })

def town_list(request):
    """List all towns"""
    towns = Town.objects.annotate(
        performer_count=Count('performer')
    ).order_by('-performer_count', 'name')
    
    # Group by county
    towns_by_county = {}
    for town in towns:
        county_name = town.county.name
        if county_name not in towns_by_county:
            towns_by_county[county_name] = []
        towns_by_county[county_name].append(town)
    
    return render(request, 'coreapp/town_list.html', {
        'towns_by_county': towns_by_county,
    })

def town_detail(request, town_id):
    """View town details"""
    town = get_object_or_404(Town, id=town_id)
    performers = Performer.objects.filter(town=town, is_verified=True)
    
    return render(request, 'coreapp/town_detail.html', {
        'town': town,
        'performers': performers,
    })

def town_performers(request, town_id):
    """All performers in a town"""
    town = get_object_or_404(Town, id=town_id)
    performers = Performer.objects.filter(town=town, is_verified=True)
    
    # Pagination
    paginator = Paginator(performers, 24)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'coreapp/town_performers.html', {
        'town': town,
        'page_obj': page_obj,
    })

# ==================== MESSAGING ====================

# ==================== MESSAGING ====================
@login_required
def inbox(request):
    """User inbox with conversations"""
    # Get all unique conversations for the user
    sent_messages = Message.objects.filter(sender=request.user)
    received_messages = Message.objects.filter(receiver=request.user)
    
    # Get unique users the current user has conversed with
    conversation_users = set()
    
    for msg in sent_messages:
        conversation_users.add(msg.receiver)
    for msg in received_messages:
        conversation_users.add(msg.sender)
    
    # Get latest message for each conversation
    conversations = []
    for user in conversation_users:
        # Get latest message between users
        latest_message = Message.objects.filter(
            Q(sender=request.user, receiver=user) | Q(sender=user, receiver=request.user)
        ).order_by('-created_at').first()
        
        # Get unread count
        unread_count = Message.objects.filter(
            sender=user, receiver=request.user, is_read=False
        ).count()
        
        # Check if user has a performer profile
        try:
            performer = user.performer_profile
            is_performer = True
            is_vip = performer.is_vip
            is_verified = performer.is_verified
            is_online = performer.is_live  # Using is_live as online status for now
        except Performer.DoesNotExist:
            is_performer = False
            is_vip = False
            is_verified = False
            is_online = False
        
        conversations.append({
            'user': user,
            'latest_message': latest_message,
            'unread_count': unread_count,
            'is_performer': is_performer,
            'is_vip': is_vip,
            'is_verified': is_verified,
            'is_online': is_online,
        })
    
    # Sort conversations by latest message time
    conversations.sort(key=lambda x: x['latest_message'].created_at if x['latest_message'] else timezone.now(), reverse=True)
    
    # Get messages for active conversation
    active_user = None
    active_user_id = request.GET.get('user')
    
    if active_user_id:
        try:
            active_user = User.objects.get(id=active_user_id)
        except User.DoesNotExist:
            pass
    elif conversations:
        active_user = conversations[0]['user'] if conversations else None
    
    active_messages = []
    if active_user:
        # Get all messages between users
        active_messages = Message.objects.filter(
            Q(sender=request.user, receiver=active_user) | Q(sender=active_user, receiver=request.user)
        ).order_by('created_at')
        
        # Mark messages as read
        Message.objects.filter(
            sender=active_user, receiver=request.user, is_read=False
        ).update(is_read=True)
    
    # Get total unread messages for badge
    unread_total = Message.objects.filter(receiver=request.user, is_read=False).count()
    
    context = {
        'conversations': conversations,
        'active_user': active_user,
        'active_messages': active_messages,
        'unread_total': unread_total,
    }
    
    return render(request, 'coreapp/inbox.html', context)

@login_required
def send_message_view(request):
    """Send a message via AJAX"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            receiver_id = data.get('receiver_id')
            content = data.get('content')
            
            if not receiver_id or not content:
                return JsonResponse({'error': 'Missing data'}, status=400)
            
            receiver = User.objects.get(id=receiver_id)
            
            # Create message
            message = Message.objects.create(
                sender=request.user,
                receiver=receiver,
                content=content,
                is_read=False
            )
            
            return JsonResponse({
                'success': True,
                'message_id': message.id,
                'sender': request.user.username,
                'content': message.content,
                'created_at': message.created_at.strftime('%I:%M %p'),
                'formatted_date': message.created_at.strftime('%Y-%m-%d'),
            })
            
        except User.DoesNotExist:
            return JsonResponse({'error': 'User not found'}, status=404)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    
    return JsonResponse({'error': 'Invalid request method'}, status=405)

@login_required
def get_messages(request, user_id):
    """Get messages for a specific user via AJAX"""
    try:
        other_user = User.objects.get(id=user_id)
        
        # Get all messages between users
        messages = Message.objects.filter(
            Q(sender=request.user, receiver=other_user) | 
            Q(sender=other_user, receiver=request.user)
        ).order_by('created_at')
        
        # Mark messages as read
        Message.objects.filter(
            sender=other_user, receiver=request.user, is_read=False
        ).update(is_read=True)
        
        messages_data = []
        for msg in messages:
            messages_data.append({
                'id': msg.id,
                'sender_id': msg.sender.id,
                'sender_username': msg.sender.username,
                'content': msg.content,
                'is_read': msg.is_read,
                'created_at': msg.created_at.strftime('%I:%M %p'),
                'date': msg.created_at.strftime('%Y-%m-%d'),
                'is_sender': msg.sender == request.user,
            })
        
        return JsonResponse({
            'success': True,
            'messages': messages_data,
            'other_user': {
                'id': other_user.id,
                'username': other_user.username,
                'first_name': other_user.first_name or '',
                'last_name': other_user.last_name or '',
            }
        })
        
    except User.DoesNotExist:
        return JsonResponse({'error': 'User not found'}, status=404)

@login_required
def mark_as_read(request, message_id):
    """Mark a message as read"""
    try:
        message = Message.objects.get(id=message_id, receiver=request.user)
        message.is_read = True
        message.save()
        return JsonResponse({'success': True})
    except Message.DoesNotExist:
        return JsonResponse({'error': 'Message not found'}, status=404)

@login_required
def message_detail(request, message_id):
    """View message details"""
    message = get_object_or_404(Message, id=message_id)
    
    # Check permissions
    if request.user not in [message.sender, message.receiver]:
        messages.error(request, 'You do not have permission to view this message.')
        return redirect('inbox')
    
    # Mark as read
    if message.receiver == request.user and not message.is_read:
        message.is_read = True
        message.save()
    
    return render(request, 'coreapp/message_detail.html', {'message': message})

@login_required
def send_message(request, username):
    """Send a message to another user (form view)"""
    receiver = get_object_or_404(User, username=username)
    
    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.sender = request.user
            message.receiver = receiver
            message.save()
            
            messages.success(request, 'Message sent successfully!')
            return redirect('inbox')
    else:
        form = MessageForm()
    
    context = {
        'form': form,
        'receiver': receiver,
    }
    
    return render(request, 'coreapp/send_message.html', context)

@login_required
def message_thread(request, username):
    """Message thread with a user"""
    other_user = get_object_or_404(User, username=username)
    
    # Get all messages between users
    thread_messages = Message.objects.filter(
        Q(sender=request.user, receiver=other_user) |
        Q(sender=other_user, receiver=request.user)
    ).order_by('created_at')
    
    # Mark messages as read
    Message.objects.filter(
        sender=other_user, receiver=request.user, is_read=False
    ).update(is_read=True)
    
    return render(request, 'coreapp/message_thread.html', {
        'other_user': other_user,
        'messages': thread_messages,
    })
# ==================== REVIEWS & RATINGS ====================

@login_required
def my_reviews(request):
    """User's reviews"""
    performer = get_object_or_404(Performer, user=request.user)
    
    # Reviews received
    reviews_received = Review.objects.filter(performer=performer).order_by('-created_at')
    
    # Reviews given
    reviews_given = Review.objects.filter(reviewer=request.user).order_by('-created_at')
    
    context = {
        'reviews_received': reviews_received,
        'reviews_given': reviews_given,
    }
    
    return render(request, 'coreapp/my_reviews.html', context)

@login_required
def create_review(request, booking_id):
    """Create a review for a booking"""
    booking = get_object_or_404(Booking, id=booking_id, client=request.user)
    
    # Check if booking is completed
    if booking.status != 'completed':
        messages.error(request, 'You can only review completed bookings.')
        return redirect('booking_detail', booking_id=booking.id)
    
    # Check if review already exists
    if hasattr(booking, 'review'):
        messages.error(request, 'You have already reviewed this booking.')
        return redirect('booking_detail', booking_id=booking.id)
    
    if request.method == 'POST':
        rating = request.POST.get('rating')
        comment = request.POST.get('comment')
        is_anonymous = request.POST.get('is_anonymous') == 'on'
        
        review = Review.objects.create(
            booking=booking,
            reviewer=request.user,
            performer=booking.performer,
            rating=rating,
            comment=comment,
            is_anonymous=is_anonymous
        )
        
        messages.success(request, 'Review submitted successfully!')
        return redirect('booking_detail', booking_id=booking.id)
    
    return render(request, 'coreapp/create_review.html', {'booking': booking})

@login_required
def edit_review(request, review_id):
    """Edit a review"""
    review = get_object_or_404(Review, id=review_id, reviewer=request.user)
    
    if request.method == 'POST':
        review.rating = request.POST.get('rating')
        review.comment = request.POST.get('comment')
        review.is_anonymous = request.POST.get('is_anonymous') == 'on'
        review.save()
        
        messages.success(request, 'Review updated successfully!')
        return redirect('my_reviews')
    
    return render(request, 'coreapp/edit_review.html', {'review': review})

@login_required
def delete_review(request, review_id):
    """Delete a review"""
    review = get_object_or_404(Review, id=review_id, reviewer=request.user)
    
    if request.method == 'POST':
        review.delete()
        messages.success(request, 'Review deleted successfully!')
        return redirect('my_reviews')
    
    return render(request, 'coreapp/delete_review.html', {'review': review})

# ==================== SERVICES ====================

def service_list(request):
    """List all services"""
    services = Service.objects.all().order_by('category', 'name')
    
    # Group by category
    services_by_category = {}
    for service in services:
        if service.category not in services_by_category:
            services_by_category[service.category] = []
        services_by_category[service.category].append(service)
    
    return render(request, 'coreapp/service_list.html', {
        'services_by_category': services_by_category,
    })

def service_detail(request, service_id):
    """Service details"""
    service = get_object_or_404(Service, id=service_id)
    
    # Performers offering this service
    performers = Performer.objects.filter(
        services__contains=[service.name],
        is_verified=True
    )[:12]
    
    return render(request, 'coreapp/service_detail.html', {
        'service': service,
        'performers': performers,
    })

def service_performers(request, service_id):
    """All performers offering a service"""
    service = get_object_or_404(Service, id=service_id)
    performers = Performer.objects.filter(
        services__contains=[service.name],
        is_verified=True
    )
    
    # Pagination
    paginator = Paginator(performers, 24)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'coreapp/service_performers.html', {
        'service': service,
        'page_obj': page_obj,
    })

# ==================== DASHBOARD & STATISTICS ====================

@login_required
def dashboard(request):
    """User dashboard"""
    performer = get_object_or_404(Performer, user=request.user)
    
    # Statistics
    total_bookings = Booking.objects.filter(performer=performer).count()
    completed_bookings = Booking.objects.filter(performer=performer, status='completed').count()
    total_earnings = Booking.objects.filter(
        performer=performer,
        status='completed'
    ).aggregate(Sum('amount'))['amount__sum'] or 0
    
    recent_bookings = Booking.objects.filter(performer=performer).order_by('-booking_date')[:5]
    upcoming_bookings = Booking.objects.filter(
        performer=performer,
        booking_date__gte=timezone.now(),
        status='confirmed'
    ).order_by('booking_date')[:5]
    
    context = {
        'performer': performer,
        'total_bookings': total_bookings,
        'completed_bookings': completed_bookings,
        'total_earnings': total_earnings,
        'recent_bookings': recent_bookings,
        'upcoming_bookings': upcoming_bookings,
    }
    
    return render(request, 'coreapp/dashboard.html', context)

@login_required
def performer_stats(request):
    """Performer statistics (admin only)"""
    if not request.user.is_staff:
        return redirect('home')
    
    # Statistics by county
    counties = County.objects.annotate(
        performer_count=Count('performer'),
        live_count=Count('performer', filter=Q(performer__is_live=True)),
        vip_count=Count('performer', filter=Q(performer__is_vip=True))
    ).order_by('-performer_count')
    
    # Statistics by gender
    gender_stats = Performer.objects.values('gender').annotate(
        count=Count('id')
    ).order_by('-count')
    
    return render(request, 'coreapp/performer_stats.html', {
        'counties': counties,
        'gender_stats': gender_stats,
    })

@login_required
def booking_stats(request):
    """Booking statistics (admin only)"""
    if not request.user.is_staff:
        return redirect('home')
    
    # Booking status statistics
    status_stats = Booking.objects.values('status').annotate(
        count=Count('id'),
        total_amount=Sum('amount')
    ).order_by('-count')
    
    # Recent bookings
    recent_bookings = Booking.objects.select_related(
        'client', 'performer', 'performer__user'
    ).order_by('-created_at')[:20]
    
    return render(request, 'coreapp/booking_stats.html', {
        'status_stats': status_stats,
        'recent_bookings': recent_bookings,
    })

# ==================== API ENDPOINTS ====================

def stream_status_api(request, stream_id):
    """API: Get stream status"""
    stream = get_object_or_404(LiveStream, id=stream_id)
    
    data = {
        'is_active': stream.is_active,
        'viewer_count': stream.viewer_count,
        'title': stream.title,
        'performer': stream.performer.user.username,
    }
    
    return JsonResponse(data)

def chat_messages_api(request, stream_id):
    """API: Get chat messages for stream"""
    # In production, use WebSockets
    messages = []  # Placeholder
    return JsonResponse({'messages': messages})

def update_viewer_count_api(request, stream_id):
    """API: Update viewer count"""
    if request.method == 'POST':
        stream = get_object_or_404(LiveStream, id=stream_id)
        action = request.POST.get('action')
        
        if action == 'join':
            stream.viewer_count += 1
        elif action == 'leave':
            stream.viewer_count = max(0, stream.viewer_count - 1)
        
        stream.save()
        
        return JsonResponse({'viewer_count': stream.viewer_count})
    
    return JsonResponse({'error': 'Invalid request'}, status=400)

def get_performers_api(request):
    """API: Get performers with filtering"""
    performers = Performer.objects.filter(is_verified=True).values(
        'id', 'user__username', 'age', 'gender', 
        'county__name', 'town__name', 'is_live', 'is_vip'
    )[:50]
    
    return JsonResponse(list(performers), safe=False)

# ==================== ERROR PAGES ====================

def custom_404(request, exception):
    """Custom 404 page"""
    return render(request, 'coreapp/404.html', status=404)

def custom_500(request):
    """Custom 500 page"""
    return render(request, 'coreapp/500.html', status=500)

# views.py
from django.http import JsonResponse

def get_towns_for_county(request, county_id):
    """API endpoint to get towns for a county"""
    towns = Town.objects.filter(county_id=county_id).order_by('name')
    data = [{'id': town.id, 'name': town.name} for town in towns]
    return JsonResponse(data, safe=False)