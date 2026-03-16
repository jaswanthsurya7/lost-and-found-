from django.db import models

class Item(models.Model):
    ITEM_TYPE_CHOICES = [
        ('Lost', 'Lost'),
        ('Found', 'Found'),
    ]
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Claimed', 'Claimed'),
        ('Resolved', 'Resolved'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    date_reported = models.DateField(auto_now_add=True)
    contact_name = models.CharField(max_length=100)
    contact_email = models.EmailField()
    item_type = models.CharField(max_length=10, choices=ITEM_TYPE_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    image_url = models.URLField(blank=True, null=True, help_text="Optional image URL")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.item_type})"

class ClaimRequest(models.Model):
    item = models.ForeignKey(Item, on_delete=models.CASCADE, related_name='claims')
    claimant_name = models.CharField(max_length=100)
    claimant_email = models.EmailField()
    message = models.TextField()
    request_date = models.DateTimeField(auto_now_add=True)
    is_approved = models.BooleanField(default=False)

    def __str__(self):
        return f"Claim for {self.item.title} by {self.claimant_name}"
