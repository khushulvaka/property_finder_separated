from django.db import migrations


def create_additional_sample_properties(apps, schema_editor):
    User = apps.get_model('auth', 'User')
    Category = apps.get_model('properties', 'Category')
    Property = apps.get_model('properties', 'Property')

    if Property.objects.count() >= 3:
        return

    sample_user = User.objects.filter(username='sampleagent').first()
    if not sample_user:
        return

    categories = {
        'Luxury': Category.objects.get_or_create(name='Luxury')[0],
        'Urban': Category.objects.get_or_create(name='Urban')[0],
        'Country': Category.objects.get_or_create(name='Country')[0],
    }

    Property.objects.get_or_create(
        title='Urban Skyline Apartment',
        defaults={
            'owner': sample_user,
            'description': 'A contemporary 2-bedroom apartment overlooking the city skyline with premium finishes, concierge support, and easy access to transit.',
            'price': '820000.00',
            'location': 'New York, NY',
            'property_type': 'apartment',
            'listing_type': 'buy',
            'bedrooms': 2,
            'bathrooms': 2,
            'area_sqft': 1250,
            'amenities': 'Gym, Parking, Balcony, Doorman',
            'furnished': True,
            'is_featured': True,
            'approval_status': 'approved',
            'status': 'available',
            'category': categories['Urban'],
        },
    )

    Property.objects.get_or_create(
        title='Countryside Estate Retreat',
        defaults={
            'owner': sample_user,
            'description': 'A peaceful 5-acre estate with gardens, a modern kitchen, and wide-open living spaces, ideal for family retreats or a quiet weekend escape.',
            'price': '980000.00',
            'location': 'Napa Valley, CA',
            'property_type': 'house',
            'listing_type': 'buy',
            'bedrooms': 4,
            'bathrooms': 3,
            'area_sqft': 3800,
            'amenities': 'Garden, Wine cellar, Home office, Pool',
            'furnished': False,
            'is_featured': False,
            'approval_status': 'approved',
            'status': 'available',
            'category': categories['Country'],
        },
    )


class Migration(migrations.Migration):

    dependencies = [
        ('properties', '0002_sample_data'),
    ]

    operations = [
        migrations.RunPython(create_additional_sample_properties),
    ]
