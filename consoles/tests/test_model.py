from django.core.exceptions import ValidationError
from django.test import TestCase
from consoles import models


class ManufacturerTest(TestCase):
    
    def test_create_manuf(self):
        name="FONY Entertainment"
        slug="fony-entertainment"
        country="india"
        description="nice corp with a lot of games"
        founded_in=1972

        manufacturer = models.Manufacturer.objects.create(
            name=name,
            slug=slug,
            country=country,
            description=description,
            founded_in=founded_in
        )

        self.assertEqual(manufacturer.name, name)
        self.assertEqual(manufacturer.country, country)
        self.assertEqual(manufacturer.description, description)
        self.assertEqual(manufacturer.founded_in, founded_in)
        self.assertEqual(manufacturer.slug,slug)
        
    def test_slug_auto_generation(self):
        manufacturer = models.Manufacturer.objects.create(
            name="FONY Entertainment",
            country="India",
            description="Gaming Corp",
            founded_in=1972)

        self.assertEqual(manufacturer.slug, "fony-entertainment")

    def test_invalid_founded_year(self):
        manufacturer = models.Manufacturer(
            name="FONY",
            country="India",
            description="Gaming Corp",
            founded_in=1971)
        
        with self.assertRaises(ValidationError):
            manufacturer.full_clean()

    def test_manufacturer_str(self):
        manufacturer = models.Manufacturer.objects.create(
            name="FONY Entertainment",
            country="India",
            description="Gaming Corp",
            founded_in=1972)

        self.assertEqual(str(manufacturer),"FONY Entertainment")

    def test_website_field(self):
        manufacturer = models.Manufacturer.objects.create(
            name="FONY Entertainment",
            country="India",
            description="Gaming Corp",
            founded_in=1972)

        self.assertEqual(manufacturer.website, "")


class ConsoleTest(TestCase):
    def test_create_console(self):
        name="Nintendo Switch Lite"
        release_year = 1973
        console_type = "handheld"
        description = "handheld portable console"
        is_active = False
        generation = 2
        
        manufacturer = models.Manufacturer.objects.create(
            name="Sony",
            country="Japan",
            description="Gaming company",
            founded_in=1994
        )

        console = models.Console.objects.create(
            name=name,
            release_year = release_year,
            console_type = console_type,
            description = description,
            is_active=is_active,
            generation=generation,
            manufacturer=manufacturer
        )
        self.assertEqual(console.name, name)
        self.assertEqual(console.release_year, release_year)
        self.assertEqual(console.console_type, console_type)
        self.assertEqual(console.description, description)
        self.assertEqual(console.is_active, is_active)
        self.assertEqual(console.generation, generation)
        self.assertEqual(console.manufacturer, manufacturer)

    def test_console_slug_generation(self):
        manufacturer = models.Manufacturer.objects.create(
            name="FONY Entertainment",
            country="India",
            description="Gaming Corp",
            founded_in=1972)
        
        console = models.Console.objects.create(
            name="Nintendo Switch Lite",
            release_year = 1973,
            console_type = "handheld",
            description = "handheld portable console",
            is_active = False,
            generation = 2,
            manufacturer=manufacturer,
            image= ''
        )
        self.assertEqual(console.slug, "nintendo-switch-lite")
        self.assertEqual(console.is_active, False)
        self.assertEqual(console.image, '')
        
    def test_console_str(self):
        manufacturer = models.Manufacturer.objects.create(
            name="Sony",
            country="Japan",
            description="Gaming company",
            founded_in=1994
        )

        console = models.Console.objects.create(
            name="Nintendo Switch Lite",
            release_year = 1973,
            console_type = "handheld",
            description = "handheld portable console",
            is_active = False,
            generation = 2,
            manufacturer=manufacturer,
        )
        self.assertEqual(str(console),console.name)

    def test_console_release_year(self):
        manufacturer = models.Manufacturer.objects.create(
            name="Sony",
            country="Japan",
            description="Gaming company",
            founded_in=1994
        )

        console = models.Console.objects.create(
            name="Nintendo Switch Lite",
            release_year = 1973,
            console_type = "handheld",
            description = "handheld portable console",
            is_active = False,
            generation = 2,
            manufacturer=manufacturer)

        self.assertEqual(console.release_year, 1973)

    def test_invalid_console_release_year(self):
        manufacturer = models.Manufacturer.objects.create(
            name="Sony",
            country="Japan",
            description="Gaming company",
            founded_in=1994)
    
        console = models.Console(
            name="Nintendo Switch Lite",
            release_year = 1971,
            console_type = "handheld",
            description = "handheld portable console",
            is_active = False,
            generation = 2,
            manufacturer=manufacturer)
    
        with self.assertRaises(ValidationError):
            console.full_clean()

    def test_console_gen_validation(self):
        manufacturer = models.Manufacturer.objects.create(
            name="Sony",
            country="Japan",
            description="Gaming company",
            founded_in=1994)
    
        console = models.Console(
            name="Nintendo Switch Lite",
            release_year = 1973,
            console_type = "handheld",
            description = "handheld portable console",
            is_active = False,
            generation = 2,
            manufacturer=manufacturer)
        
        self.assertEqual(console.generation, 2)
        
    def test_invalid_console_generation(self):
        manufacturer = models.Manufacturer.objects.create(
            name="Sony",
            country="Japan",
            description="Gaming company",
            founded_in=1994)
        
        console = models.Console(
            name="Nintendo Switch Lite",
            release_year=1973,
            console_type="handheld",
            description="handheld portable console",
            is_active=False,
            generation=0,
            manufacturer=manufacturer)
        
        with self.assertRaises(ValidationError):
            console.full_clean()

    def test_console_type_invalid_length(self):
        manufacturer = models.Manufacturer.objects.create(
            name="Sony",
            country="Japan",
            description="Gaming company",
            founded_in=1994)
        
        console = models.Console(
            name="Nintendo Switch Lite",
            release_year=1973,
            console_type="handheld portable console test type, this is a test",
            description="handheld portable console test type, this is a test",
            is_active=False,
            generation=2,
            manufacturer=manufacturer)
        
        with self.assertRaises(ValidationError):
            console.full_clean()

    def test_console_type_length(self):
        manufacturer = models.Manufacturer.objects.create(
            name="Sony",
            country="Japan",
            description="Gaming company",
            founded_in=1994)
            
        console = models.Console(
            name="Nintendo Switch Lite",
            release_year=1973,
            console_type="handheld",
            description="handheld console",
            is_active=False,
            generation=2,
            manufacturer=manufacturer)
            
        self.assertEqual(len(console.console_type), 8)

    def test_console_is_active(self):
        manufacturer = models.Manufacturer.objects.create(
            name="Sony",
            country="Japan",
            description="Gaming company",
            founded_in=1994)
            
        console = models.Console(
            name="Nintendo Switch Lite",
            release_year=1973,
            console_type="handheld",
            description="handheld console",
            generation=2,
            manufacturer=manufacturer)

        self.assertEqual(console.is_active, True)