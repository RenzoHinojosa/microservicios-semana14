from django.db import migrations, models

def seed_products(apps, schema_editor):
    Product = apps.get_model("catalog", "Product")
    Product.objects.bulk_create([
        Product(name="Teclado mecánico", description="Teclado compacto para oficina y desarrollo.", price="149.90", active=True),
        Product(name="Monitor profesional 27"", description="Panel IPS con resolución QHD.", price="899.00", active=True),
        Product(name="Base ergonómica", description="Soporte ajustable para laptop.", price="79.50", active=True),
    ])

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [migrations.CreateModel(name="Product", fields=[("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")), ("name", models.CharField(max_length=160)), ("description", models.TextField(blank=True)), ("price", models.DecimalField(decimal_places=2, max_digits=10)), ("active", models.BooleanField(default=True)), ("created_at", models.DateTimeField(auto_now_add=True))]), migrations.RunPython(seed_products, migrations.RunPython.noop)]
