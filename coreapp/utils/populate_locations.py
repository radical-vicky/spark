# coreapp/utils/populate_locations.py
from coreapp.models import County, Town

def populate_kenyan_locations():
    """Populate Kenyan counties and towns"""
    
    counties_data = [
        {
            'name': 'Mombasa', 'code': '001', 'is_popular': True,
            'towns': ['Mombasa Island', 'Nyali', 'Kisauni', 'Likoni', 'Changamwe', 'Mikindani', 'Bamburi', 'Shanzu']
        },
        {
            'name': 'Kwale', 'code': '002', 'is_popular': False,
            'towns': ['Ukunda', 'Msambweni', 'Lunga Lunga', 'Kinango', 'Kwale Town']
        },
        {
            'name': 'Kilifi', 'code': '003', 'is_popular': True,
            'towns': ['Kilifi Town', 'Malindi', 'Mariakani', 'Mtwapa', 'Watamu']
        },
        {
            'name': 'Tana River', 'code': '004', 'is_popular': False,
            'towns': ['Hola', 'Garsen', 'Madogo', 'Kipini']
        },
        {
            'name': 'Lamu', 'code': '005', 'is_popular': True,
            'towns': ['Lamu Town', 'Mpeketoni', 'Faza', 'Witu']
        },
        {
            'name': 'Taita-Taveta', 'code': '006', 'is_popular': False,
            'towns': ['Voi', 'Wundanyi', 'Mwatate', 'Taveta']
        },
        {
            'name': 'Garissa', 'code': '007', 'is_popular': False,
            'towns': ['Garissa Town', 'Balambala', 'Fafi', 'Dadaab']
        },
        {
            'name': 'Wajir', 'code': '008', 'is_popular': False,
            'towns': ['Wajir Town', 'Buna', 'Eldas', 'Tarbaj']
        },
        {
            'name': 'Mandera', 'code': '009', 'is_popular': False,
            'towns': ['Mandera Town', 'Banisa', 'Lafey', 'Kotulo']
        },
        {
            'name': 'Marsabit', 'code': '010', 'is_popular': False,
            'towns': ['Marsabit Town', 'Moyale', 'Laisamis', 'North Horr']
        },
        {
            'name': 'Isiolo', 'code': '011', 'is_popular': False,
            'towns': ['Isiolo Town', 'Garba Tulla', 'Merti']
        },
        {
            'name': 'Meru', 'code': '012', 'is_popular': True,
            'towns': ['Meru Town', 'Maua', 'Nkubu', 'Timau']
        },
        {
            'name': 'Tharaka-Nithi', 'code': '013', 'is_popular': False,
            'towns': ['Chuka', 'Kathwana', 'Marimanti']
        },
        {
            'name': 'Embu', 'code': '014', 'is_popular': False,
            'towns': ['Embu Town', 'Runyenjes', 'Siakago']
        },
        {
            'name': 'Kitui', 'code': '015', 'is_popular': False,
            'towns': ['Kitui Town', 'Mwingi', 'Mutomo']
        },
        {
            'name': 'Machakos', 'code': '016', 'is_popular': True,
            'towns': ['Machakos Town', 'Athi River', 'Mlolongo', 'Tala']
        },
        {
            'name': 'Makueni', 'code': '017', 'is_popular': False,
            'towns': ['Wote', 'Mtito Andei', 'Makindu', 'Kibwezi']
        },
        {
            'name': 'Nyandarua', 'code': '018', 'is_popular': False,
            'towns': ['Ol Kalou', 'Ndaragwa', 'Nyahururu']
        },
        {
            'name': 'Nyeri', 'code': '019', 'is_popular': True,
            'towns': ['Nyeri Town', 'Karatina', 'Othaya', 'Mweiga']
        },
        {
            'name': 'Kirinyaga', 'code': '020', 'is_popular': False,
            'towns': ['Kerugoya', 'Sagana', 'Wanguru', 'Kutus']
        },
        {
            'name': "Murang'a", 'code': '021', 'is_popular': True,
            'towns': ["Murang'a Town", 'Kangema', 'Kahuro', 'Kandara']
        },
        {
            'name': 'Kiambu', 'code': '022', 'is_popular': True,
            'towns': ['Kiambu Town', 'Thika', 'Ruiru', 'Kikuyu', 'Limuru', 'Juja']
        },
        {
            'name': 'Turkana', 'code': '023', 'is_popular': False,
            'towns': ['Lodwar', 'Kakuma', 'Lokichogio']
        },
        {
            'name': 'West Pokot', 'code': '024', 'is_popular': False,
            'towns': ['Kapenguria', 'Kacheliba', 'Sigor']
        },
        {
            'name': 'Samburu', 'code': '025', 'is_popular': False,
            'towns': ['Maralal', 'Baragoi', 'Wamba']
        },
        {
            'name': 'Trans-Nzoia', 'code': '026', 'is_popular': False,
            'towns': ['Kitale', 'Kiminini', 'Endebess']
        },
        {
            'name': 'Uasin Gishu', 'code': '027', 'is_popular': True,
            'towns': ['Eldoret', 'Ziwa', 'Soy', 'Kesses']
        },
        {
            'name': 'Elgeyo-Marakwet', 'code': '028', 'is_popular': False,
            'towns': ['Iten', 'Tambach', 'Chepkorio']
        },
        {
            'name': 'Nandi', 'code': '029', 'is_popular': False,
            'towns': ['Kapsabet', 'Nandi Hills', 'Mosoriot']
        },
        {
            'name': 'Baringo', 'code': '030', 'is_popular': False,
            'towns': ['Kabarnet', 'Eldama Ravine', 'Marigat']
        },
        {
            'name': 'Laikipia', 'code': '031', 'is_popular': False,
            'towns': ['Nanyuki', 'Rumuruti', 'Nyahururu']
        },
        {
            'name': 'Nakuru', 'code': '032', 'is_popular': True,
            'towns': ['Nakuru Town', 'Naivasha', 'Gilgil', 'Molo', 'Njoro']
        },
        {
            'name': 'Narok', 'code': '033', 'is_popular': True,
            'towns': ['Narok Town', 'Kilgoris', 'Suswa']
        },
        {
            'name': 'Kajiado', 'code': '034', 'is_popular': True,
            'towns': ['Kajiado Town', 'Ongata Rongai', 'Kitengela', 'Ngong']
        },
        {
            'name': 'Kericho', 'code': '035', 'is_popular': False,
            'towns': ['Kericho Town', 'Litein', 'Buret']
        },
        {
            'name': 'Bomet', 'code': '036', 'is_popular': False,
            'towns': ['Bomet Town', 'Longisa', 'Sotik']
        },
        {
            'name': 'Kakamega', 'code': '037', 'is_popular': True,
            'towns': ['Kakamega Town', 'Mumias', 'Malava', 'Butere']
        },
        {
            'name': 'Vihiga', 'code': '038', 'is_popular': False,
            'towns': ['Mbale', 'Luanda', 'Emuhaya']
        },
        {
            'name': 'Bungoma', 'code': '039', 'is_popular': False,
            'towns': ['Bungoma Town', 'Webuye', 'Kimilili']
        },
        {
            'name': 'Busia', 'code': '040', 'is_popular': False,
            'towns': ['Busia Town', 'Port Victoria', 'Nambale']
        },
        {
            'name': 'Siaya', 'code': '041', 'is_popular': False,
            'towns': ['Siaya Town', 'Ukwala', 'Bondo']
        },
        {
            'name': 'Kisumu', 'code': '042', 'is_popular': True,
            'towns': ['Kisumu City', 'Maseno', 'Muhoroni', 'Ahero']
        },
        {
            'name': 'Homa Bay', 'code': '043', 'is_popular': False,
            'towns': ['Homa Bay Town', 'Kendu Bay', 'Mbita']
        },
        {
            'name': 'Migori', 'code': '044', 'is_popular': False,
            'towns': ['Migori Town', 'Rongo', 'Awendo']
        },
        {
            'name': 'Kisii', 'code': '045', 'is_popular': True,
            'towns': ['Kisii Town', 'Ogembo', 'Nyamache', 'Suneka']
        },
        {
            'name': 'Nyamira', 'code': '046', 'is_popular': False,
            'towns': ['Nyamira Town', 'Keroka', 'Manga']
        },
        {
            'name': 'Nairobi', 'code': '047', 'is_popular': True,
            'towns': [
                'Nairobi CBD', 'Westlands', 'Kilimani', 'Karen', 'Langata',
                'Parklands', 'Upper Hill', 'Industrial Area', 'South B', 'South C',
                'Eastleigh', 'Donholm', 'Embakasi', 'Kasarani', 'Kayole',
                'Dandora', 'Kibera', 'Mathare', 'Huruma', 'Githurai',
                'Muthaiga', 'Lavington', 'Runda', 'Ngong Road', 'Adams Arcade',
                'Umoja', 'Buruburu', 'Komarock', 'Roysambu', 'Zimmerman'
            ]
        },
    ]
    
    total_counties = 0
    total_towns = 0
    
    for county_info in counties_data:
        county, created = County.objects.update_or_create(
            name=county_info['name'],
            defaults={
                'code': county_info['code'],
                'is_popular': county_info['is_popular']
            }
        )
        
        for town_name in county_info['towns']:
            Town.objects.get_or_create(
                name=town_name,
                county=county
            )
        
        total_counties += 1
        total_towns += len(county_info['towns'])
        print(f"✓ {county.name}: {len(county_info['towns'])} towns")
    
    print(f"\n✅ Successfully populated {total_counties} counties with {total_towns} towns")
    return total_counties, total_towns