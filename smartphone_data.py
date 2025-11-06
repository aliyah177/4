"""
Database Smartphone dengan Spesifikasi Lengkap
"""

SMARTPHONES = [
    {
        'id': 1,
        'name': 'Samsung Galaxy S24 Ultra',
        'brand': 'Samsung',
        'price': 18999000,  # Harga dalam Rupiah
        'camera': 200,  # Megapixel kamera utama
        'ram': 12,  # GB
        'battery': 5000,  # mAh
        'storage': 512,  # GB
        'image': 'samsung-s24-ultra.jpg',
        'description': 'Flagship Samsung dengan kamera 200MP dan S Pen'
    },
    {
        'id': 2,
        'name': 'iPhone 15 Pro Max',
        'brand': 'Apple',
        'price': 21999000,
        'camera': 48,
        'ram': 8,
        'battery': 4422,
        'storage': 256,
        'image': 'iphone-15-pro-max.jpg',
        'description': 'iPhone premium dengan chip A17 Pro dan titanium design'
    },
    {
        'id': 3,
        'name': 'Xiaomi 14 Ultra',
        'brand': 'Xiaomi',
        'price': 16999000,
        'camera': 50,
        'ram': 16,
        'battery': 5000,
        'storage': 512,
        'image': 'xiaomi-14-ultra.jpg',
        'description': 'Flagship Xiaomi dengan Leica camera system'
    },
    {
        'id': 4,
        'name': 'OPPO Find X7 Ultra',
        'brand': 'OPPO',
        'price': 15999000,
        'camera': 50,
        'ram': 16,
        'battery': 5000,
        'storage': 512,
        'image': 'oppo-find-x7-ultra.jpg',
        'description': 'Flagship OPPO dengan dual periscope telephoto'
    },
    {
        'id': 5,
        'name': 'Google Pixel 8 Pro',
        'brand': 'Google',
        'price': 14999000,
        'camera': 50,
        'ram': 12,
        'battery': 5050,
        'storage': 256,
        'image': 'pixel-8-pro.jpg',
        'description': 'Smartphone Google dengan AI photography terbaik'
    },
    {
        'id': 6,
        'name': 'Vivo X100 Pro',
        'brand': 'Vivo',
        'price': 13999000,
        'camera': 50,
        'ram': 12,
        'battery': 5400,
        'storage': 256,
        'image': 'vivo-x100-pro.jpg',
        'description': 'Flagship Vivo dengan ZEISS optics'
    },
    {
        'id': 7,
        'name': 'OnePlus 12',
        'brand': 'OnePlus',
        'price': 11999000,
        'camera': 50,
        'ram': 16,
        'battery': 5400,
        'storage': 512,
        'image': 'oneplus-12.jpg',
        'description': 'Flagship killer dengan Hasselblad camera'
    },
    {
        'id': 8,
        'name': 'Realme GT 5 Pro',
        'brand': 'Realme',
        'price': 8999000,
        'camera': 50,
        'ram': 12,
        'battery': 5400,
        'storage': 256,
        'image': 'realme-gt-5-pro.jpg',
        'description': 'Flagship affordable dengan performa tinggi'
    },
    {
        'id': 9,
        'name': 'ASUS ROG Phone 8 Pro',
        'brand': 'ASUS',
        'price': 17999000,
        'camera': 50,
        'ram': 24,
        'battery': 5500,
        'storage': 1024,
        'image': 'rog-phone-8-pro.jpg',
        'description': 'Gaming phone dengan RAM 24GB'
    },
    {
        'id': 10,
        'name': 'Nothing Phone 2',
        'brand': 'Nothing',
        'price': 7999000,
        'camera': 50,
        'ram': 12,
        'battery': 4700,
        'storage': 256,
        'image': 'nothing-phone-2.jpg',
        'description': 'Smartphone unik dengan Glyph Interface'
    },
    {
        'id': 11,
        'name': 'Xiaomi Redmi Note 13 Pro',
        'brand': 'Xiaomi',
        'price': 4499000,
        'camera': 200,
        'ram': 8,
        'battery': 5000,
        'storage': 256,
        'image': 'redmi-note-13-pro.jpg',
        'description': 'Mid-range dengan kamera 200MP'
    },
    {
        'id': 12,
        'name': 'Samsung Galaxy A54',
        'brand': 'Samsung',
        'price': 5499000,
        'camera': 50,
        'ram': 8,
        'battery': 5000,
        'storage': 256,
        'image': 'galaxy-a54.jpg',
        'description': 'Mid-range Samsung dengan OIS'
    }
]

def get_all_smartphones():
    """Dapatkan semua data smartphone"""
    return SMARTPHONES

def get_smartphone_by_id(smartphone_id):
    """Dapatkan smartphone berdasarkan ID"""
    for phone in SMARTPHONES:
        if phone['id'] == smartphone_id:
            return phone
    return None

def get_criteria_data():
    """
    Dapatkan data kriteria untuk algoritma SAW
    Returns: dict dengan format {smartphone_name: {criteria: value}}
    """
    criteria_data = {}
    for phone in SMARTPHONES:
        criteria_data[phone['name']] = {
            'harga': phone['price'],
            'kamera': phone['camera'],
            'ram': phone['ram'],
            'baterai': phone['battery'],
            'storage': phone['storage']
        }
    return criteria_data

def get_criteria_types():
    """
    Definisi tipe kriteria (benefit atau cost)
    """
    return {
        'harga': 'cost',  # Semakin rendah semakin baik
        'kamera': 'benefit',  # Semakin tinggi semakin baik
        'ram': 'benefit',
        'baterai': 'benefit',
        'storage': 'benefit'
    }

def format_price(price):
    """Format harga ke format Rupiah"""
    return f"Rp {price:,.0f}".replace(',', '.')
