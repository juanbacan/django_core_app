# Generated manually for Facebook page tokens longer than 255 chars

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0006_customuser_email_unico'),
    ]

    operations = [
        migrations.AlterField(
            model_name='credencialesapi',
            name='facebook_token',
            field=models.TextField(blank=True, null=True),
        ),
    ]
