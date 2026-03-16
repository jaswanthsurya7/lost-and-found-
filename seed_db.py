import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()

from myapp.models import Item

def seed_data():
    items_data = [
        {
            'title': 'Apple AirPods Pro',
            'description': 'Found a white pair of AirPods Pro in a black protective case near the library entrance.',
            'category': 'Electronics',
            'location': 'Main Library Entrance',
            'contact_name': 'Campus Security',
            'contact_email': 'security@campus.edu',
            'item_type': 'Found',
            'status': 'Pending',
            'image_url': 'https://images.unsplash.com/photo-1600294037681-c80b4cb5b434?q=80&w=2070&auto=format&fit=crop'
        },
        {
            'title': 'Blue Hydroflask Water Bottle',
            'description': 'I lost my 32oz blue Hydroflask. It has several stickers on it, including a national park sticker.',
            'category': 'Accessories',
            'location': 'Science Building, Room 402',
            'contact_name': 'Sarah Jenkins',
            'contact_email': 'sarah.j@student.edu',
            'item_type': 'Lost',
            'status': 'Pending',
            'image_url': 'https://images.unsplash.com/photo-1602143407151-7111542de6e8?q=80&w=1974&auto=format&fit=crop'
        },
        {
            'title': 'Black Leather Wallet',
            'description': 'Found a black bi-fold wallet. I have turned it in to the Student Union Front Desk.',
            'category': 'Personal Items',
            'location': 'Student Union Cafeteria',
            'contact_name': 'Student Union Desk',
            'contact_email': 'union@campus.edu',
            'item_type': 'Found',
            'status': 'Claimed',
            'image_url': 'https://images.unsplash.com/photo-1627123424574-724758594e93?q=80&w=1974&auto=format&fit=crop'
        },
        {
            'title': 'Keys on a Red Lanyard',
            'description': 'Lost my dorm keys. They are attached to a bright red lanyard. Urgent!',
            'category': 'Keys',
            'location': 'North Campus Parking Lot',
            'contact_name': 'Mike Davis',
            'contact_email': 'mdavis22@student.edu',
            'item_type': 'Lost',
            'status': 'Pending',
            'image_url': 'https://images.unsplash.com/photo-1582136006129-2d1ae2750eac?q=80&w=2070&auto=format&fit=crop'
        },
         {
            'title': 'MacBook Charger',
            'description': 'Found a white USB-C Mac charger plugged into a wall outlet in the study hall.',
            'category': 'Electronics',
            'location': 'Study Hall C',
            'contact_name': 'Alex Rivera',
            'contact_email': 'arivera@student.edu',
            'item_type': 'Found',
            'status': 'Pending',
            'image_url': 'https://images.unsplash.com/photo-1583863788434-e58a36330cf0?q=80&w=1974&auto=format&fit=crop'
        }
    ]

    for data in items_data:
        # Check if item already exists to avoid duplicates
        if not Item.objects.filter(title=data['title']).exists():
            Item.objects.create(**data)
            print(f"Created item: {data['title']}")
        else:
            print(f"Item already exists: {data['title']}")

    print("\nDatabase successfully seeded with beautiful demo items!")

if __name__ == '__main__':
    seed_data()
