# coreapp/utils/populate_locations.py
import os
import django
import sys

# Setup Django
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'yourproject.settings')
django.setup()

from coreapp.models import County, Town

def populate_kenyan_locations():
    """Populate Kenyan counties and towns"""
    
    # First, clear existing data (optional)
    print("Clearing existing data...")
    Town.objects.all().delete()
    County.objects.all().delete()
    
    counties_data = [
        {
            'name': 'Nairobi', 'code': '047', 'is_popular': True,
            'towns': [
                'Nairobi CBD', 'Westlands', 'Kilimani', 'Karen', 'Langata',
                'Parklands', 'Upper Hill', 'Industrial Area', 'South B', 'South C',
                'Eastleigh', 'Donholm', 'Embakasi', 'Kasarani', 'Kayole',
                'Dandora', 'Kibera', 'Mathare', 'Huruma', 'Githurai'
            ]
        },
        {
            'name': 'Mombasa', 'code': '001', 'is_popular': True,
            'towns': ['Mombasa Island', 'Nyali', 'Kisauni', 'Likoni', 'Changamwe', 'Mikindani']
        },
        {
            'name': 'Kiambu', 'code': '022', 'is_popular': True,
            'towns': ['Kiambu Town', 'Thika', 'Ruiru', 'Kikuyu', 'Limuru', 'Gatundu', 'Juja']
        },
        {
            'name': 'Nakuru', 'code': '032', 'is_popular': True,
            'towns': ['Nakuru Town', 'Naivasha', 'Gilgil', 'Molo', 'Njoro']
        },
        {
            'name': 'Kisumu', 'code': '042', 'is_popular': True,
            'towns': ['Kisumu City', 'Maseno', 'Muhoroni', 'Ahero', 'Katito']
        },
        {
            'name': 'Machakos', 'code': '016', 'is_popular': True,
            'towns': ['Machakos Town', 'Athi River', 'Mlolongo', 'Tala', 'Kathiani']
        },
        {
            'name': 'Uasin Gishu', 'code': '027', 'is_popular': True,
            'towns': ['Eldoret', 'Ziwa', 'Soy', 'Kesses', 'Moiben']
        },
        {
            'name': 'Kilifi', 'code': '003', 'is_popular': True,
            'towns': ['Kilifi Town', 'Malindi', 'Mariakani', 'Mtwapa', 'Watamu']
        },
        {
            'name': 'Nyeri', 'code': '019', 'is_popular': True,
            'towns': ['Nyeri Town', 'Karatina', 'Othaya', 'Mweiga', 'Chinga']
        },
        {
            'name': 'Kakamega', 'code': '037', 'is_popular': True,
            'towns': ['Kakamega Town', 'Mumias', 'Malava', 'Butere', 'Shinyalu']
        },
    ]
    
    total_counties = 0
    total_towns = 0
    
    for county_info in counties_data:
        # Create county
        county = County.objects.create(
            name=county_info['name'],
            code=county_info['code'],
            is_popular=county_info['is_popular']
        )
        
        # Create towns for this county
        for town_name in county_info['towns']:
            Town.objects.create(
                name=town_name,
                county=county
            )
            total_towns += 1
        
        total_counties += 1
        print(f"✓ {county.name}: {len(county_info['towns'])} towns")
    
    print(f"\n✅ Successfully populated {total_counties} counties with {total_towns} towns")
    return total_counties, total_towns

if __name__ == '__main__':
    populate_kenyan_locations()