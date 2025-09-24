# api/management/commands/load_products.py

import csv
from django.core.management.base import BaseCommand
from api.models import Product, Category

class Command(BaseCommand):
    help = 'Loads products from a CSV file into the database.'

    def add_arguments(self, parser):
        parser.add_argument('csv_file', type=str, help='The path to the CSV file.')

    def handle(self, *args, **kwargs):
        csv_file_path = kwargs['csv_file']
        
        with open(csv_file_path, 'r') as file:
            reader = csv.reader(file)
            # Skip the header row
            next(reader)  

            for row in reader:
                name, description, price, stock, category_name = row
                
                # Get or create the category
                category, created = Category.objects.get_or_create(name=category_name)

                # Create the product
                Product.objects.create(
                    name=name,
                    description=description,
                    price=float(price),
                    stock=int(stock),
                    category=category
                )
                self.stdout.write(self.style.SUCCESS(f'Successfully added product: {name}'))

        self.stdout.write(self.style.SUCCESS('Product data loaded successfully!'))