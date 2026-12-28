from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Registration",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("full_name", models.CharField(max_length=120)),
                ("email", models.EmailField(max_length=254)),
                ("phone", models.CharField(max_length=15)),
                ("event_name", models.CharField(choices=[("Tech Summit 2027", "Tech Summit 2027"), ("Design Workshop", "Design Workshop"), ("Startup Meetup", "Startup Meetup")], max_length=80)),
                ("registered_at", models.DateTimeField(auto_now_add=True)),
            ],
            options={"ordering": ["-registered_at"]},
        ),
    ]
