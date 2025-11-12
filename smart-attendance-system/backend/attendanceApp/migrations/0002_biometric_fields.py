from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('attendanceApp', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='student',
            name='face_encoding',
            field=models.TextField(blank=True, help_text='Stored face encoding data', null=True),
        ),
        migrations.AddField(
            model_name='student',
            name='biometric_status',
            field=models.CharField(
                choices=[('NOT_ENROLLED', 'Not Enrolled'), ('ENROLLED', 'Enrolled'), ('FAILED', 'Enrollment Failed')],
                default='NOT_ENROLLED',
                max_length=20,
            ),
        ),
        migrations.AddField(
            model_name='student',
            name='face_capture_date',
            field=models.DateTimeField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name='student',
            name='fingerprint_id',
            field=models.CharField(blank=True, max_length=100, null=True),
        ),
    ]
