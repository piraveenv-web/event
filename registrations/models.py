from django.db import models

class Registration(models.Model):
    EVENT_CHOICES = [
        ("Tech Summit 2027", "Tech Summit 2027"),
        ("Design Workshop", "Design Workshop"),
        ("Startup Meetup", "Startup Meetup"),
    ]
    full_name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    event_name = models.CharField(max_length=80, choices=EVENT_CHOICES)
    registered_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-registered_at"]

    def __str__(self):
        return f"{self.full_name} - {self.event_name}"
