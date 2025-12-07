from django.core.management.base import BaseCommand
from coreapp.models import County, Town, Service

COUNTIES_DATA = [
    {'name': 'Nairobi', 'code': 'NBO', 'is_popular': True},
    {'name': 'Mombasa', 'code': 'MBA', 'is_popular': True},
    {'name': 'Kisumu', 'code': 'KSM', 'is_popular': True},
    {'name': 'Nakuru', 'code': 'NKR', 'is_popular': True},
    {'name': 'Kiambu', 'code': 'KMB', 'is_popular': True},
    {'name': 'Machakos', 'code': 'MKS', 'is_popular': True},
    # Add all 47 counties...
]

TOWNS_DATA = [
    # Nairobi towns
    {'name': 'Nairobi CBD', 'county': 'NBO'},
    {'name': 'Westlands', 'county': 'NBO'},
    {'name': 'Kilimani', 'county': 'NBO'},
    # ... all other towns
]

SERVICES_DATA = [
    {'name': 'Dinner Date', 'category': 'social', 'icon': 'fa-utensils'},
    {'name': 'Travel Companion', 'category': 'social', 'icon': 'fa-plane'},
    {'name': 'Massage', 'category': 'wellness', 'icon': 'fa-spa'},
    # ... other services
]

class Command(BaseCommand):
    help = 'Populate initial data for LiveConnect Kenya'
    
    def handle(self, *args, **kwargs):
        # Create counties
        for county_data in COUNTIES_DATA:
            County.objects.get_or_create(
                code=county_data['code'],
                defaults=county_data
            )
        
        # Create towns
        for town_data in TOWNS_DATA:
            county = County.objects.get(code=town_data.pop('county'))
            Town.objects.get_or_create(
                name=town_data['name'],
                county=county,
                defaults=town_data
            )
        
        # Create services
        for service_data in SERVICES_DATA:
            Service.objects.get_or_create(
                name=service_data['name'],
                defaults=service_data
            )
        
        self.stdout.write(self.style.SUCCESS('Successfully populated initial data'))