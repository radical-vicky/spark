from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django_countries.fields import CountryField

class County(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10, unique=True)
    is_popular = models.BooleanField(default=False)
    
    class Meta:
        verbose_name_plural = "Counties"
        ordering = ['name']
    
    def __str__(self):
        return self.name

class Town(models.Model):
    name = models.CharField(max_length=100)
    county = models.ForeignKey(County, on_delete=models.CASCADE, related_name='towns')
    
    def __str__(self):
        return f"{self.name}, {self.county.name}"

class Performer(models.Model):
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='performer_profile')
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    age = models.PositiveIntegerField()
    phone_number = models.CharField(max_length=15)
    whatsapp_number = models.CharField(max_length=15, blank=True)
    
    county = models.ForeignKey(County, on_delete=models.SET_NULL, null=True, blank=True)
    town = models.ForeignKey(Town, on_delete=models.SET_NULL, null=True, blank=True)
    specific_location = models.CharField(max_length=200, blank=True)
    
    bio = models.TextField(blank=True)
    profile_image = models.ImageField(upload_to='performer_profiles/', blank=True)
    cover_image = models.ImageField(upload_to='performer_covers/', blank=True)
    
    is_verified = models.BooleanField(default=False)
    is_vip = models.BooleanField(default=False)
    is_live = models.BooleanField(default=False)
    
    services = models.JSONField(default=list, blank=True)  # Store as list of services
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-is_vip', '-is_live', 'user__username']
    
    def __str__(self):
        return f"{self.user.username} - {self.get_gender_display()}, {self.age}"

class LiveStream(models.Model):
    performer = models.ForeignKey(Performer, on_delete=models.CASCADE, related_name='livestreams')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    stream_url = models.URLField(blank=True)  # RTMP or WebRTC URL
    thumbnail = models.ImageField(upload_to='stream_thumbnails/', blank=True)
    
    is_active = models.BooleanField(default=False)
    viewer_count = models.PositiveIntegerField(default=0)
    max_viewers = models.PositiveIntegerField(default=100)
    
    start_time = models.DateTimeField(default=timezone.now)
    end_time = models.DateTimeField(null=True, blank=True)
    
    tags = models.JSONField(default=list, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-is_active', '-start_time']
    
    def __str__(self):
        return f"{self.performer.user.username} - {self.title}"

class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
        ('completed', 'Completed'),
    ]
    
    client = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings_made')
    performer = models.ForeignKey(Performer, on_delete=models.CASCADE, related_name='bookings_received')
    
    booking_date = models.DateTimeField()
    duration_hours = models.PositiveIntegerField(default=1)
    location = models.CharField(max_length=200)
    special_requests = models.TextField(blank=True)
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-booking_date']
    
    def __str__(self):
        return f"Booking #{self.id} - {self.client.username} with {self.performer.user.username}"

class Service(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    category = models.CharField(max_length=50)
    icon = models.CharField(max_length=50, blank=True)  # FontAwesome icon class
    
    def __str__(self):
        return self.name

class Review(models.Model):
    RATING_CHOICES = [
        (1, '★'),
        (2, '★★'),
        (3, '★★★'),
        (4, '★★★★'),
        (5, '★★★★★'),
    ]
    
    booking = models.OneToOneField(Booking, on_delete=models.CASCADE, related_name='review')
    reviewer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews_given')
    performer = models.ForeignKey(Performer, on_delete=models.CASCADE, related_name='reviews_received')
    
    rating = models.PositiveIntegerField(choices=RATING_CHOICES)
    comment = models.TextField()
    is_anonymous = models.BooleanField(default=False)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.reviewer.username} - {self.rating} stars"

class Message(models.Model):
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_messages')
    receiver = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_messages')
    
    content = models.TextField()
    is_read = models.BooleanField(default=False)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.sender.username} → {self.receiver.username}"