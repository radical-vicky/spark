# coreapp/migrations/0002_populate_counties_and_towns.py
from django.db import migrations

def populate_counties(apps, schema_editor):
    County = apps.get_model('coreapp', 'County')
    Town = apps.get_model('coreapp', 'Town')
    
    # List of Kenyan counties with their codes and major towns
    counties_data = [
        {
            'name': 'Mombasa', 'code': '001', 'is_popular': True,
            'towns': ['Mombasa CBD', 'Nyali', 'Kisauni', 'Likoni', 'Changamwe', 'Mikindani']
        },
        {
            'name': 'Kwale', 'code': '002', 'is_popular': False,
            'towns': ['Ukunda', 'Msambweni', 'Lunga Lunga', 'Kinango', 'Kwale']
        },
        {
            'name': 'Kilifi', 'code': '003', 'is_popular': True,
            'towns': ['Malindi', 'Kilifi', 'Mariakani', 'Mtwapa', 'Watamu', 'Kaloleni']
        },
        {
            'name': 'Tana River', 'code': '004', 'is_popular': False,
            'towns': ['Hola', 'Garsen', 'Madogo', 'Kipini']
        },
        {
            'name': 'Lamu', 'code': '005', 'is_popular': True,
            'towns': ['Lamu Town', 'Mpeketoni', 'Faza', 'Witu', 'Kiunga']
        },
        {
            'name': 'Taita-Taveta', 'code': '006', 'is_popular': False,
            'towns': ['Voi', 'Wundanyi', 'Mwatate', 'Taveta']
        },
        {
            'name': 'Garissa', 'code': '007', 'is_popular': False,
            'towns': ['Garissa', 'Balambala', 'Fafi', 'Ijara', 'Dadaab']
        },
        {
            'name': 'Wajir', 'code': '008', 'is_popular': False,
            'towns': ['Wajir', 'Buna', 'Eldas', 'Tarbaj', 'Habaswein']
        },
        {
            'name': 'Mandera', 'code': '009', 'is_popular': False,
            'towns': ['Mandera', 'Banisa', 'Lafey', 'Kotulo']
        },
        {
            'name': 'Marsabit', 'code': '010', 'is_popular': False,
            'towns': ['Marsabit', 'Moyale', 'Laisamis', 'North Horr']
        },
        {
            'name': 'Isiolo', 'code': '011', 'is_popular': False,
            'towns': ['Isiolo', 'Garba Tulla', 'Merti']
        },
        {
            'name': 'Meru', 'code': '012', 'is_popular': True,
            'towns': ['Meru Town', 'Maua', 'Nkubu', 'Timau', 'Laare', 'Miathene']
        },
        {
            'name': 'Tharaka-Nithi', 'code': '013', 'is_popular': False,
            'towns': ['Chuka', 'Kathwana', 'Marimanti', 'Maga']
        },
        {
            'name': 'Embu', 'code': '014', 'is_popular': False,
            'towns': ['Embu', 'Runyenjes', 'Siakago', 'Manyatta']
        },
        {
            'name': 'Kitui', 'code': '015', 'is_popular': False,
            'towns': ['Kitui', 'Mwingi', 'Mutomo', 'Kathekani']
        },
        {
            'name': 'Machakos', 'code': '016', 'is_popular': True,
            'towns': ['Machakos', 'Athi River', 'Mlolongo', 'Tala', 'Kathiani', 'Mwala']
        },
        {
            'name': 'Makueni', 'code': '017', 'is_popular': False,
            'towns': ['Wote', 'Mtito Andei', 'Makindu', 'Kibwezi', 'Sultan Hamud']
        },
        {
            'name': 'Nyandarua', 'code': '018', 'is_popular': False,
            'towns': ['Ol Kalou', 'Ndaragwa', 'Nyahururu', 'Engineer']
        },
        {
            'name': 'Nyeri', 'code': '019', 'is_popular': True,
            'towns': ['Nyeri', 'Karatina', 'Othaya', 'Mweiga', 'Chinga']
        },
        {
            'name': 'Kirinyaga', 'code': '020', 'is_popular': False,
            'towns': ['Kerugoya', 'Sagana', 'Wanguru', 'Baricho', 'Kutus']
        },
        {
            'name': "Murang'a", 'code': '021', 'is_popular': True,
            'towns': ['Muranga', 'Kangema', 'Kahuro', 'Kiharu', 'Kandara']
        },
        {
            'name': 'Kiambu', 'code': '022', 'is_popular': True,
            'towns': ['Kiambu', 'Thika', 'Ruiru', 'Kikuyu', 'Limuru', 'Gatundu', 'Juja']
        },
        {
            'name': 'Turkana', 'code': '023', 'is_popular': False,
            'towns': ['Lodwar', 'Kakuma', 'Lokichogio', 'Kalokol']
        },
        {
            'name': 'West Pokot', 'code': '024', 'is_popular': False,
            'towns': ['Kapenguria', 'Kacheliba', 'Sigor', 'Chepareria']
        },
        {
            'name': 'Samburu', 'code': '025', 'is_popular': False,
            'towns': ['Maralal', 'Baragoi', 'Wamba', 'South Horr']
        },
        {
            'name': 'Trans-Nzoia', 'code': '026', 'is_popular': False,
            'towns': ['Kitale', 'Kiminini', 'Endebess', 'Saboti']
        },
        {
            'name': 'Uasin Gishu', 'code': '027', 'is_popular': True,
            'towns': ['Eldoret', 'Ziwa', 'Soy', 'Kesses', 'Moiben']
        },
        {
            'name': 'Elgeyo-Marakwet', 'code': '028', 'is_popular': False,
            'towns': ['Iten', 'Tambach', 'Chesoi', 'Chepkorio']
        },
        {
            'name': 'Nandi', 'code': '029', 'is_popular': False,
            'towns': ['Kapsabet', 'Nandi Hills', 'Mosoriot', 'Kabiyet']
        },
        {
            'name': 'Baringo', 'code': '030', 'is_popular': False,
            'towns': ['Kabarnet', 'Eldama Ravine', 'Marigat', 'Mogotio']
        },
        {
            'name': 'Laikipia', 'code': '031', 'is_popular': False,
            'towns': ['Nanyuki', 'Rumuruti', 'Nyahururu', 'Dol Dol']
        },
        {
            'name': 'Nakuru', 'code': '032', 'is_popular': True,
            'towns': ['Nakuru', 'Naivasha', 'Gilgil', 'Molo', 'Njoro', 'Bahati']
        },
        {
            'name': 'Narok', 'code': '033', 'is_popular': True,
            'towns': ['Narok', 'Kilgoris', 'Suswa', 'Lolgorien']
        },
        {
            'name': 'Kajiado', 'code': '034', 'is_popular': True,
            'towns': ['Kajiado', 'Ongata Rongai', 'Kitengela', 'Isinya', 'Ngong']
        },
        {
            'name': 'Kericho', 'code': '035', 'is_popular': False,
            'towns': ['Kericho', 'Litein', 'Buret', 'Soin', 'Belgut']
        },
        {
            'name': 'Bomet', 'code': '036', 'is_popular': False,
            'towns': ['Bomet', 'Longisa', 'Sotik', 'Chepalungu']
        },
        {
            'name': 'Kakamega', 'code': '037', 'is_popular': True,
            'towns': ['Kakamega', 'Mumias', 'Malava', 'Butere', 'Shinyalu']
        },
        {
            'name': 'Vihiga', 'code': '038', 'is_popular': False,
            'towns': ['Mbale', 'Luanda', 'Emuhaya', 'Hamisi']
        },
        {
            'name': 'Bungoma', 'code': '039', 'is_popular': False,
            'towns': ['Bungoma', 'Webuye', 'Kimilili', 'Sirisia', 'Tongaren']
        },
        {
            'name': 'Busia', 'code': '040', 'is_popular': False,
            'towns': ['Busia', 'Port Victoria', 'Nambale', 'Funyula']
        },
        {
            'name': 'Siaya', 'code': '041', 'is_popular': False,
            'towns': ['Siaya', 'Ukwala', 'Ugunja', 'Bondo', 'Rarieda']
        },
        {
            'name': 'Kisumu', 'code': '042', 'is_popular': True,
            'towns': ['Kisumu', 'Maseno', 'Muhoroni', 'Ahero', 'Katito']
        },
        {
            'name': 'Homa Bay', 'code': '043', 'is_popular': False,
            'towns': ['Homa Bay', 'Kendu Bay', 'Rangwe', 'Mbita', 'Oyugis']
        },
        {
            'name': 'Migori', 'code': '044', 'is_popular': False,
            'towns': ['Migori', 'Rongo', 'Awendo', 'Suna', 'Uriri']
        },
        {
            'name': 'Kisii', 'code': '045', 'is_popular': True,
            'towns': ['Kisii', 'Ogembo', 'Nyamache', 'Tabaka', 'Suneka']
        },
        {
            'name': 'Nyamira', 'code': '046', 'is_popular': False,
            'towns': ['Nyamira', 'Keroka', 'Manga', 'Ekerenyo', 'Gesima']
        },
        {
            'name': 'Nairobi', 'code': '047', 'is_popular': True,
            'towns': [
                'Nairobi CBD', 'Westlands', 'Kilimani', 'Karen', 'Langata',
                'Parklands', 'Upper Hill', 'Industrial Area', 'South B', 'South C',
                'Eastleigh', 'Donholm', 'Embakasi', 'Kasarani', 'Ruiru (Nairobi part)',
                'Kayole', 'Dandora', 'Kibera', 'Mathare', 'Huruma', 'Githurai',
                'Muthaiga', 'Lavington', 'Runda', 'Ngong Road', 'Adams Arcade'
            ]
        },
    ]
    
    # Create counties and towns
    for county_info in counties_data:
        county, created = County.objects.get_or_create(
            name=county_info['name'],
            defaults={'code': county_info['code'], 'is_popular': county_info['is_popular']}
        )
        
        # Create towns for this county
        for town_name in county_info['towns']:
            Town.objects.get_or_create(
                name=town_name,
                county=county,
                defaults={'county': county}
            )

def reverse_population(apps, schema_editor):
    County = apps.get_model('coreapp', 'County')
    Town = apps.get_model('coreapp', 'Town')
    
    # Delete all towns and counties
    Town.objects.all().delete()
    County.objects.all().delete()

class Migration(migrations.Migration):
    dependencies = [
        ('coreapp', '0001_initial'),  # Your initial migration
    ]
    
    operations = [
        migrations.RunPython(populate_counties, reverse_population),
    ]