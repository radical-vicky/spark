"""
URL configuration for coreapp.
"""
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views



urlpatterns = [
    # ==================== PUBLIC PAGES ====================
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('terms/', views.terms, name='terms'),
    path('privacy/', views.privacy, name='privacy'),
    
    # ==================== AUTHENTICATION ====================
    # Registration
    path('register/', views.register, name='register'),
    
    # Login/Logout
    path('login/', auth_views.LoginView.as_view(
        template_name='coreapp/login.html',
        redirect_authenticated_user=True
    ), name='login'),
    
    path('logout/', auth_views.LogoutView.as_view(
        next_page='coreapp:home'
    ), name='logout'),
    
    # Password reset
    path('password-reset/', auth_views.PasswordResetView.as_view(
        template_name='coreapp/password_reset.html',
        email_template_name='coreapp/emails/password_reset_email.html',
        subject_template_name='coreapp/emails/password_reset_subject.txt'
    ), name='password_reset'),
    
    path('password-reset/done/', auth_views.PasswordResetDoneView.as_view(
        template_name='coreapp/password_reset_done.html'
    ), name='password_reset_done'),
    
    path('password-reset-confirm/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(
        template_name='coreapp/password_reset_confirm.html'
    ), name='password_reset_confirm'),
    
    path('password-reset-complete/', auth_views.PasswordResetCompleteView.as_view(
        template_name='coreapp/password_reset_complete.html'
    ), name='password_reset_complete'),
    
    # ==================== USER PROFILES ====================
    path('profile/', views.profile, name='profile'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
    path('profile/settings/', views.account_settings, name='account_settings'),
    
    # ==================== PERFORMERS ====================
    # List and search performers
    path('performers/', views.performer_list, name='performer_list'),
    path('performers/search/', views.performer_search, name='performer_search'),
    
    # Individual performer
    path('performers/<str:username>/', views.performer_detail, name='performer_detail'),
    path('performers/<str:username>/reviews/', views.performer_reviews, name='performer_reviews'),
    path('performers/<str:username>/gallery/', views.performer_gallery, name='performer_gallery'),
    
    # ==================== LIVE STREAMING ====================
    path('live/', views.live_now, name='live_now'),
    path('live/featured/', views.featured_streams, name='featured_streams'),
    path('go-live/', views.go_live, name='go_live'),
    path('live/<int:stream_id>/', views.live_stream, name='live_stream'),
    path('live/<int:stream_id>/chat/', views.stream_chat, name='stream_chat'),
    path('live/<int:stream_id>/end/', views.end_stream, name='end_stream'),
    
    # ==================== BOOKINGS ====================
    path('bookings/', views.my_bookings, name='my_bookings'),
    path('bookings/new/<int:performer_id>/', views.create_booking, name='create_booking'),
    path('bookings/<int:booking_id>/', views.booking_detail, name='booking_detail'),
    path('bookings/<int:booking_id>/cancel/', views.cancel_booking, name='cancel_booking'),
    path('bookings/<int:booking_id>/confirm/', views.confirm_booking, name='confirm_booking'),
    path('bookings/<int:booking_id>/complete/', views.complete_booking, name='complete_booking'),
    
    # ==================== LOCATIONS ====================
    # Counties
    path('counties/', views.county_list, name='county_list'),
    path('counties/<str:county_code>/', views.county_detail, name='county_detail'),
    path('counties/<str:county_code>/performers/', views.county_performers, name='county_performers'),
    path('counties/<str:county_code>/live/', views.county_live_streams, name='county_live_streams'),
    
    # Towns
    path('towns/', views.town_list, name='town_list'),
    path('towns/<int:town_id>/', views.town_detail, name='town_detail'),
    path('towns/<int:town_id>/performers/', views.town_performers, name='town_performers'),
    
    # ==================== MESSAGING ====================
     # Messaging
    path('messages/', views.inbox, name='inbox'),
    path('messages/send/', views.send_message_view, name='send_message_ajax'),
    path('messages/<int:user_id>/', views.get_messages, name='get_messages'),
    path('messages/mark-read/<int:message_id>/', views.mark_as_read, name='mark_as_read'),
    path('message/<str:username>/', views.send_message, name='send_message'),
    path('messages/thread/<str:username>/', views.message_thread, name='message_thread'),
    path('message/<int:message_id>/', views.message_detail, name='message_detail'),
    
    # ==================== REVIEWS & RATINGS ====================
    path('reviews/', views.my_reviews, name='my_reviews'),
    path('reviews/new/<int:booking_id>/', views.create_review, name='create_review'),
    path('reviews/<int:review_id>/edit/', views.edit_review, name='edit_review'),
    path('reviews/<int:review_id>/delete/', views.delete_review, name='delete_review'),
    
    # ==================== SERVICES ====================
    path('services/', views.service_list, name='service_list'),
    path('services/<int:service_id>/', views.service_detail, name='service_detail'),
    path('services/<int:service_id>/performers/', views.service_performers, name='service_performers'),
    
    # ==================== STATISTICS & DASHBOARD ====================
    path('dashboard/', views.dashboard, name='dashboard'),
    path('stats/performers/', views.performer_stats, name='performer_stats'),
    path('stats/bookings/', views.booking_stats, name='booking_stats'),
    
    # ==================== API ENDPOINTS ====================
    path('api/stream-status/<int:stream_id>/', views.stream_status_api, name='stream_status_api'),
    path('api/chat-messages/<int:stream_id>/', views.chat_messages_api, name='chat_messages_api'),
    path('api/update-viewer-count/<int:stream_id>/', views.update_viewer_count_api, name='update_viewer_count_api'),
    path('api/get-performers/', views.get_performers_api, name='get_performers_api'),
    path('api/towns/<int:county_id>/', views.get_towns_by_county, name='get_towns_by_county'),
    # urls.py
    path('api/county/<int:county_id>/towns/', views.get_towns_for_county, name='county_towns'),
    
    # ==================== ERROR PAGES ====================
    path('error/404/', views.custom_404, name='custom_404'),
    path('error/500/', views.custom_500, name='custom_500'),
    
    # ==================== UTILITY PAGES ====================
    path('faq/', views.faq, name='faq'),
    path('help/', views.help_center, name='help_center'),
    path('safety/', views.safety_guidelines, name='safety_guidelines'),
    path('community-guidelines/', views.community_guidelines, name='community_guidelines'),
]

# Add these to your views.py
"""
# Error handlers
def custom_404(request, exception):
    return render(request, 'coreapp/404.html', status=404)

def custom_500(request):
    return render(request, 'coreapp/500.html', status=500)

# Add other view functions as needed
"""