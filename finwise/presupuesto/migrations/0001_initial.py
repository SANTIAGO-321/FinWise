from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='Presupuesto',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nombre', models.CharField(max_length=100)),
                ('categoria', models.CharField(choices=[('alimentacion', '🍔 Alimentación'), ('transporte', '🚗 Transporte'), ('vivienda', '🏠 Vivienda'), ('salud', '💊 Salud'), ('educacion', '📚 Educación'), ('entretenimiento', '🎮 Entretenimiento'), ('ropa', '👗 Ropa'), ('tecnologia', '💻 Tecnología'), ('viajes', '✈️ Viajes'), ('otros', '📦 Otros')], default='otros', max_length=50)),
                ('monto_limite', models.DecimalField(decimal_places=2, max_digits=14)),
                ('monto_gastado', models.DecimalField(decimal_places=2, default=0, max_digits=14)),
                ('periodo', models.CharField(choices=[('semanal', 'Semanal'), ('quincenal', 'Quincenal'), ('mensual', 'Mensual'), ('anual', 'Anual')], default='mensual', max_length=20)),
                ('fecha_inicio', models.DateField()),
                ('fecha_fin', models.DateField()),
                ('descripcion', models.TextField(blank=True, null=True)),
                ('creado', models.DateTimeField(auto_now_add=True)),
                ('usuario', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='presupuestos', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'ordering': ['-creado'],
            },
        ),
    ]
