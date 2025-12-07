from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Performer, County, Town, LiveStream, Booking, Message

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=30, required=True)
    last_name = forms.CharField(max_length=30, required=True)
    
    class Meta:
        model = User
        fields = ('username', 'email', 'first_name', 'last_name', 'password1', 'password2')


# forms.py
class PerformerRegistrationForm(forms.ModelForm):
    phone_number = forms.CharField(
        max_length=15,
        widget=forms.TextInput(attrs={
            'placeholder': '07XX XXX XXX',
            'pattern': '[0-9]{10,15}'
        })
    )
    whatsapp_number = forms.CharField(
        max_length=15,
        required=False,
        widget=forms.TextInput(attrs={
            'placeholder': 'Optional - 07XX XXX XXX'
        })
    )
    age = forms.IntegerField(min_value=18, max_value=100)
    
    class Meta:
        model = Performer
        fields = ['gender', 'age', 'phone_number', 'whatsapp_number', 
                 'county', 'town', 'specific_location', 'bio',
                 'profile_image', 'cover_image']
        widgets = {
            'county': forms.Select(attrs={'class': 'form-control'}),
            'town': forms.Select(attrs={'class': 'form-control'}),
            'specific_location': forms.TextInput(attrs={'placeholder': 'e.g., Clay City, Kasarani'}),
            'bio': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Tell us about yourself...'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # Order counties alphabetically
        self.fields['county'].queryset = County.objects.all().order_by('name')
        
        # IMPORTANT: Set towns queryset to ALL towns initially
        self.fields['town'].queryset = Town.objects.all().order_by('name')
        
        # If form has data, filter towns based on selected county
        if 'county' in self.data:
            try:
                county_id = int(self.data.get('county'))
                self.fields['town'].queryset = Town.objects.filter(
                    county_id=county_id
                ).order_by('name')
            except (ValueError, TypeError):
                pass  # Invalid input, use default queryset
        elif self.instance.pk and self.instance.county:
            # If editing existing instance with county
            self.fields['town'].queryset = Town.objects.filter(
                county=self.instance.county
            ).order_by('name')
         
class LiveStreamForm(forms.ModelForm):
    class Meta:
        model = LiveStream
        fields = ['title', 'description', 'thumbnail']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Enter stream title'}),
            'description': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Describe your stream...'}),
        }

class BookingForm(forms.ModelForm):
    booking_date = forms.DateTimeField(
        widget=forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        input_formats=['%Y-%m-%dT%H:%M']
    )
    
    class Meta:
        model = Booking
        fields = ['booking_date', 'duration_hours', 'location', 'special_requests', 'amount']
        widgets = {
            'location': forms.TextInput(attrs={'placeholder': 'Meeting location'}),
            'special_requests': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Any special requests...'}),
            'duration_hours': forms.NumberInput(attrs={'min': 1, 'max': 24}),
            'amount': forms.NumberInput(attrs={'step': '0.01', 'min': '0'}),
        }

class MessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ['content']
        widgets = {
            'content': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Type your message here...',
                'class': 'message-input'
            }),
        }

# forms.py - Fix the ending (remove trailing comma and closing quote)
class SearchForm(forms.Form):
    county = forms.ModelChoiceField(
        queryset=County.objects.filter(is_popular=True),
        required=False,
        empty_label="All Counties"
    )
    town = forms.ModelChoiceField(
        queryset=Town.objects.all(),
        required=False,
        empty_label="All Towns"
    )
    gender = forms.ChoiceField(
        choices=[('', 'Any Gender')] + Performer.GENDER_CHOICES,
        required=False
    )
    min_age = forms.IntegerField(min_value=18, max_value=100, required=False, initial=18)
    max_age = forms.IntegerField(min_value=18, max_value=100, required=False, initial=40)
    is_live = forms.BooleanField(required=False, label='Live Now Only')
    is_vip = forms.BooleanField(required=False, label='VIP Only')
    is_verified = forms.BooleanField(required=False, label='Verified Only')
    # Remove the trailing comma and closing quote from here