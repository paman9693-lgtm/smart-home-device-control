from django.db import models


class Device(models.Model):
    class Category(models.TextChoices):
        LIGHT = 'light', 'Light'
        FAN = 'fan', 'Fan'
        TV = 'tv', 'TV'
        OTHER = 'other', 'Other'

    name = models.CharField(max_length=80)
    category = models.CharField(
        max_length=10,
        choices=Category.choices,
        default=Category.OTHER,
    )
    is_on = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name', 'id']

    def __str__(self):
        return self.name
