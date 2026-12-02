import django.db.models.functions.text
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0005_avisos_masivos'),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            state_operations=[
                migrations.AddConstraint(
                    model_name='customuser',
                    constraint=models.UniqueConstraint(
                        django.db.models.functions.text.Lower('email'),
                        condition=~models.Q(email=''),
                        name='core_customuser_email_lower_uniq',
                    ),
                ),
            ],
            database_operations=[
                migrations.RunSQL(
                    sql=(
                        'CREATE UNIQUE INDEX IF NOT EXISTS core_customuser_email_lower_uniq '
                        'ON core_customuser (LOWER(email)) '
                        "WHERE email <> '';"
                    ),
                    reverse_sql='DROP INDEX IF EXISTS core_customuser_email_lower_uniq;',
                ),
            ],
        ),
    ]
