from django.core.management.base import BaseCommand
from fastpass.models import ThemeZone, Attraction, Guest, TimeSlot
from datetime import time

class Command(BaseCommand):
    help = 'Seeds sample data for Endor Adventures'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding data...')

        # 1. Theme Zones
        zones_data = [
            {'name': 'Forest of Endor', 'description': 'Towering redwoods and ancient trees. Home to treehouse attractions.'},
            {'name': 'Ewok Village', 'description': 'The heart of Ewok civilization! Family-friendly rides.'},
            {'name': 'Imperial Ruins', 'description': 'Remnants of the fallen Empire. Thrill rides ahead!'},
            {'name': 'Speeder Bike Canyon', 'description': 'High-speed adventures through narrow forest paths.'},
            {'name': 'Bright Tree Grove', 'description': 'Entertainment and dining district. Live shows!'},
        ]
        
        zones = {}
        for data in zones_data:
            zone, created = ThemeZone.objects.get_or_create(name=data['name'], defaults={'description': data['description']})
            zones[data['name']] = zone
            if created:
                self.stdout.write(f'Created ThemeZone: {zone.name}')

        # 2. Attractions
        attractions_data = [
            {'name': "Wicket's Wild Treehouse Drop", 'zone': 'Forest of Endor', 'type': 'ride', 'thrill': 3, 'wait': 25, 'height': 100},
            {'name': 'Canopy Rope Bridge Walk', 'zone': 'Forest of Endor', 'type': 'experience', 'thrill': 1, 'wait': 10, 'height': 0},
            {'name': 'Gorax Cave Expedition', 'zone': 'Forest of Endor', 'type': 'ride', 'thrill': 3, 'wait': 45, 'height': 120},
            {'name': 'Log Drum Spinner', 'zone': 'Ewok Village', 'type': 'ride', 'thrill': 2, 'wait': 15, 'height': 90},
            {'name': "Chief Chirpa's Storytelling", 'zone': 'Ewok Village', 'type': 'show', 'thrill': 1, 'wait': 5, 'height': 0},
            {'name': 'Ewok Cooking Class', 'zone': 'Ewok Village', 'type': 'experience', 'thrill': 1, 'wait': 0, 'height': 0},
            {'name': 'AT-ST Rampage Coaster', 'zone': 'Imperial Ruins', 'type': 'ride', 'thrill': 4, 'wait': 60, 'height': 140},
            {'name': 'Bunker Escape Room', 'zone': 'Imperial Ruins', 'type': 'experience', 'thrill': 2, 'wait': 30, 'height': 0},
            {'name': 'Speeder Bike Chase', 'zone': 'Speeder Bike Canyon', 'type': 'ride', 'thrill': 4, 'wait': 50, 'height': 130},
            {'name': 'Scout Trooper Training', 'zone': 'Speeder Bike Canyon', 'type': 'experience', 'thrill': 3, 'wait': 20, 'height': 110},
            {'name': 'Yub Nub Celebration Show', 'zone': 'Bright Tree Grove', 'type': 'show', 'thrill': 1, 'wait': 0, 'height': 0},
            {'name': 'Endor Cantina', 'zone': 'Bright Tree Grove', 'type': 'dining', 'thrill': 1, 'wait': 15, 'height': 0},
        ]

        attractions = {}
        for data in attractions_data:
            attr, created = Attraction.objects.get_or_create(
                name=data['name'],
                zone=zones[data['zone']],
                defaults={
                    'description': f"Experience the {data['name']}!",
                    'attraction_type': data['type'],
                    'thrill_level': data['thrill'],
                    'current_wait_minutes': data['wait'],
                    'min_height_cm': data['height']
                }
            )
            attractions[data['name']] = attr
            if created:
                self.stdout.write(f"Created Attraction: {attr.name}")

        # 3. Guests
        guests_data = [
            {'first_name': 'Luke', 'last_name': 'Skywalker', 'email': 'luke@rebellion.org', 'tier': 'gold', 'height': 172},
            {'first_name': 'Leia', 'last_name': 'Organa', 'email': 'leia@rebellion.org', 'tier': 'platinum', 'height': 150},
            {'first_name': 'Han', 'last_name': 'Solo', 'email': 'han@falcon.com', 'tier': 'silver', 'height': 180},
            {'first_name': 'Wicket', 'last_name': 'Warrick', 'email': 'wicket@endor.net', 'tier': 'platinum', 'height': 80},
            {'first_name': 'Chewie', 'last_name': 'Wookiee', 'email': 'chewie@kashyyyk.com', 'tier': 'standard', 'height': 228},
        ]

        for data in guests_data:
            guest, created = Guest.objects.get_or_create(
                email=data['email'],
                defaults={
                    'first_name': data['first_name'],
                    'last_name': data['last_name'],
                    'membership_tier': data['tier'],
                    'height_cm': data['height']
                }
            )
            if created:
                self.stdout.write(f"Created Guest: {guest.full_name}")

        # 4. Time Slots
        time_slots_rides = [
            "Speeder Bike Chase", "AT-ST Rampage Coaster", "Wicket's Wild Treehouse Drop"
        ]
        times = [
            (time(9, 0), time(9, 30)),
            (time(10, 0), time(10, 30)),
            (time(11, 0), time(11, 30)),
            (time(13, 0), time(13, 30)),
            (time(14, 0), time(14, 30)),
            (time(15, 0), time(15, 30)),
        ]

        for ride_name in time_slots_rides:
            attr = attractions[ride_name]
            for start, end in times:
                slot, created = TimeSlot.objects.get_or_create(
                    attraction=attr,
                    start_time=start,
                    defaults={'end_time': end}
                )
                if created:
                    self.stdout.write(f"Created TimeSlot: {slot}")

        self.stdout.write(self.style.SUCCESS('Successfully seeded data!'))
