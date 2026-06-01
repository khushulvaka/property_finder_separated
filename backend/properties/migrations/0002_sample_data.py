from django.contrib.auth.hashers import make_password
from django.db import migrations


def create_sample_property(apps, schema_editor):
    User = apps.get_model('auth', 'User')
    Category = apps.get_model('properties', 'Category')
    Property = apps.get_model('properties', 'Property')
    Agent = apps.get_model('properties', 'Agent')

    if Property.objects.exists():
        return

    category, _ = Category.objects.get_or_create(name='Luxury')
    user, created = User.objects.get_or_create(
        username='sampleagent',
        defaults={
            'email': 'agent@example.com',
            'first_name': 'Sample',
            'last_name': 'Agent',
            'password': make_password('password123'),
        },
    )
    if created:
        user.save()

    if not Agent.objects.filter(user=user).exists():
        Agent.objects.create(
            user=user,
            phone='+1 305 555 0199',
            bio='A trusted sample agent for demonstration purposes.',
        )

    Property.objects.create(
        owner=user,
        title='Oceanview Sunset Villa',
        description='A luxurious 4-bedroom villa with panoramic ocean views, private pool, and modern amenities. Perfect for buyers who want the best of coastal living.',
        price='1650000.00',
        location='Miami, FL',
        property_type='villa',
        listing_type='buy',
        bedrooms=4,
        bathrooms=4,
        area_sqft=4200,
        amenities='Pool, Garden, Garage, Security, Smart home',
        furnished=True,
        is_featured=True,
        approval_status='approved',
        status='available',
        category=category,
    )


class Migration(migrations.Migration):

    dependencies = [
        ('properties', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_sample_property),
    ]
