# populate_locations.py
import os
import sys
import django

# Setup Django
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'yourproject.settings')
django.setup()

from coreapp.models import County, Town

def main():
    print("=== POPULATING KENYAN LOCATIONS ===")
    
    # Clear existing data
    print("Clearing existing data...")
    Town.objects.all().delete()
    County.objects.all().delete()
    print("Data cleared!")
    
    # Create all counties first
    print("\nCreating counties...")
    counties_data = [
        ('Nairobi', '047', True),
        ('Mombasa', '001', True),
        ('Kiambu', '022', True),
        ('Nakuru', '032', True),
        ('Kisumu', '042', True),
        ('Machakos', '016', True),
        ('Uasin Gishu', '027', True),
        ('Kilifi', '003', True),
        ('Nyeri', '019', True),
        ('Kakamega', '037', True),
        ('Kwale', '002', False),
        ('Kilifi', '003', True),
        ('Tana River', '004', False),
        ('Lamu', '005', True),
        ('Taita-Taveta', '006', False),
        ('Garissa', '007', False),
        ('Wajir', '008', False),
        ('Mandera', '009', False),
        ('Marsabit', '010', False),
        ('Isiolo', '011', False),
        ('Meru', '012', True),
        ('Tharaka-Nithi', '013', False),
        ('Embu', '014', False),
        ('Kitui', '015', False),
        ('Machakos', '016', True),
        ('Makueni', '017', False),
        ('Nyandarua', '018', False),
        ('Nyeri', '019', True),
        ('Kirinyaga', '020', False),
        ("Murang'a", '021', True),
        ('Kiambu', '022', True),
        ('Turkana', '023', False),
        ('West Pokot', '024', False),
        ('Samburu', '025', False),
        ('Trans-Nzoia', '026', False),
        ('Uasin Gishu', '027', True),
        ('Elgeyo-Marakwet', '028', False),
        ('Nandi', '029', False),
        ('Baringo', '030', False),
        ('Laikipia', '031', False),
        ('Nakuru', '032', True),
        ('Narok', '033', True),
        ('Kajiado', '034', True),
        ('Kericho', '035', False),
        ('Bomet', '036', False),
        ('Kakamega', '037', True),
        ('Vihiga', '038', False),
        ('Bungoma', '039', False),
        ('Busia', '040', False),
        ('Siaya', '041', False),
        ('Kisumu', '042', True),
        ('Homa Bay', '043', False),
        ('Migori', '044', False),
        ('Kisii', '045', True),
        ('Nyamira', '046', False),
    ]
    
    # Remove duplicates
    unique_counties = []
    seen = set()
    for name, code, popular in counties_data:
        if name not in seen:
            seen.add(name)
            unique_counties.append((name, code, popular))
    
    counties_dict = {}
    for name, code, popular in unique_counties:
        county = County.objects.create(name=name, code=code, is_popular=popular)
        counties_dict[name] = county
        print(f"✓ {name}")
    
    print(f"\nCreated {len(counties_dict)} counties")
    
    # Create towns
    print("\nCreating towns...")
    
    towns_by_county = {
        'Nairobi': [
            'Nairobi CBD', 'Westlands', 'Kilimani', 'Karen', 'Langata',
            'Parklands', 'Upper Hill', 'Industrial Area', 'South B', 'South C',
            'Eastleigh', 'Donholm', 'Embakasi', 'Kasarani', 'Kayole',
            'Dandora', 'Kibera', 'Mathare', 'Huruma', 'Githurai',
            'Muthaiga', 'Lavington', 'Runda', 'Ngong Road', 'Adams Arcade',
            'Umoja', 'Buruburu', 'Komarock', 'Roysambu', 'Zimmerman',
            'Kariobangi', 'Baba Dogo', 'Utawala', 'Mihango', 'Njiru',
            'Kawangware', 'Dagoretti', 'Kangemi', 'Mountain View', 'Ngara'
        ],
        'Mombasa': [
            'Mombasa Island', 'Nyali', 'Kisauni', 'Likoni', 'Changamwe',
            'Mikindani', 'Bamburi', 'Shanzu', 'Mtwapa', 'Miritini'
        ],
        'Kiambu': [
            'Kiambu Town', 'Thika', 'Ruiru', 'Kikuyu', 'Limuru',
            'Gatundu', 'Juja', 'Githunguri', 'Lari', 'Karuri',
            'Gatanga', 'Kabete', 'Ndenderu', 'Kinoo'
        ],
        'Nakuru': [
            'Nakuru Town', 'Naivasha', 'Gilgil', 'Molo', 'Njoro',
            'Bahati', 'Subukia', 'Rongai', 'Kuresoi', 'Mau Narok',
            'Solai', 'Kabarak'
        ],
        'Kisumu': [
            'Kisumu City', 'Maseno', 'Muhoroni', 'Ahero', 'Katito',
            'Chemelil', 'Kombewa', 'Nyakach', 'Kisian', 'Dago'
        ],
        'Machakos': [
            'Machakos Town', 'Athi River', 'Mlolongo', 'Tala', 'Kathiani',
            'Mwala', 'Masii', 'Kangundo', 'Matungulu', 'Kathama'
        ],
        'Uasin Gishu': [
            'Eldoret', 'Ziwa', 'Soy', 'Kesses', 'Moiben',
            'Kapseret', 'Turbo', 'Cheptiret', 'Moi''s Bridge'
        ],
        'Kilifi': [
            'Kilifi Town', 'Malindi', 'Mariakani', 'Mtwapa', 'Watamu',
            'Kaloleni', 'Rabai', 'Ganze', 'Magarini', 'Bofa'
        ],
        'Nyeri': [
            'Nyeri Town', 'Karatina', 'Othaya', 'Mweiga', 'Chinga',
            'Endarasha', 'Mahiga', 'Tetu', 'Kiganjo', 'Mukurweini'
        ],
        'Kakamega': [
            'Kakamega Town', 'Mumias', 'Malava', 'Butere', 'Shinyalu',
            'Khwisero', 'Navakholo', 'Lugari', 'Likuyani', 'Matungu'
        ],
        'Meru': [
            'Meru Town', 'Maua', 'Nkubu', 'Timau', 'Laare',
            'Miathene', 'Chogoria', 'Kianjai', 'Gitoro'
        ],
        'Kisii': [
            'Kisii Town', 'Ogembo', 'Nyamache', 'Tabaka', 'Suneka',
            'Keroka', 'Marani', 'Gesusu', 'Nyansiongo'
        ],
        'Kajiado': [
            'Kajiado Town', 'Ongata Rongai', 'Kitengela', 'Isinya', 'Ngong',
            'Oloitokitok', 'Magadi', 'Namanga', 'Kiserian'
        ],
        'Narok': [
            'Narok Town', 'Kilgoris', 'Suswa', 'Lolgorien', 'Mulot',
            'Ntulele', 'Ololulunga', 'Ewaso Ngiro'
        ],
    }
    
    total_towns = 0
    for county_name, towns in towns_by_county.items():
        if county_name in counties_dict:
            county = counties_dict[county_name]
            for town_name in towns:
                Town.objects.create(name=town_name, county=county)
            total_towns += len(towns)
            print(f"✓ {county_name}: {len(towns)} towns")
    
    print(f"\n✅ COMPLETE!")
    print(f"Total counties: {County.objects.count()}")
    print(f"Total towns: {Town.objects.count()}")

if __name__ == '__main__':
    main()