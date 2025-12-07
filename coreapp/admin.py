from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'coreapp'

urlpatterns = [
    # Public pages
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('terms/', views.terms, name='terms'),
    path('privacy/', views.privacy, name='privacy'),
    
    # Authentication
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='coreapp/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='coreapp:home'), name='logout'),
    path('password-reset/', auth_views.PasswordResetView.as_view(
        template_name='coreapp/password_reset.html'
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
    
    # User profiles
    path('profile/', views.profile, name='profile'),
    path('performers/', views.performer_list, name='performer_list'),
    path('performers/<str:username>/', views.performer_detail, name='performer_detail'),
    
    # Live streaming
    path('go-live/', views.go_live, name='go_live'),
    path('live/<int:stream_id>/', views.live_stream, name='live_stream'),
    
    # Bookings
    path('book/<int:performer_id>/', views.create_booking, name='create_booking'),
    path('booking/<int:booking_id>/', views.booking_detail, name='booking_detail'),
    
    # Locations
    path('counties/', views.county_list, name='county_list'),
    path('counties/<str:county_code>/', views.county_detail, name='county_detail'),
    
    # Messaging
    path('inbox/', views.inbox, name='inbox'),
    path('message/<str:username>/', views.send_message, name='send_message'),
]