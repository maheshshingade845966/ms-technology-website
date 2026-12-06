from django.db import models


class Enquiry(models.Model):
    SERVICE_CHOICES = [
        ("Website Development", "Website Development"),
        ("E-commerce Solutions", "E-commerce Solutions"),
        ("Custom Business Software", "Custom Business Software"),
        ("AI & Automation", "AI & Automation"),
        ("Other", "Other"),
    ]

    name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    service = models.CharField(max_length=60, choices=SERVICE_CHOICES)
    message = models.TextField(max_length=3000)
    created_at = models.DateTimeField(auto_now_add=True)
    is_contacted = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} — {self.service}"
