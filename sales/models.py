from django.conf import settings
from django.db import models
from core.models import TenantAwareModel


class Lead(TenantAwareModel):
    class Status(models.TextChoices):
        NEW = "NEW", "New"
        CONTACTED = "CONTACTED", "Contacted"
        QUALIFIED = "QUALIFIED", "Qualified"

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    company_name = models.CharField(max_length=255)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.NEW)

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.company_name})"


class Account(TenantAwareModel):
    name = models.CharField(max_length=255)
    industry = models.CharField(max_length=100, blank=True)
    website = models.URLField(blank=True)

    def __str__(self):
        return self.name


class Contact(TenantAwareModel):
    account = models.ForeignKey(Account, on_delete=models.CASCADE, related_name="contacts")
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    job_title = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Deal(TenantAwareModel):
    class Stage(models.TextChoices):
        DISCOVERY = "DISCOVERY", "Discovery"
        PROPOSAL = "PROPOSAL", "Proposal"
        NEGOTIATION = "NEGOTIATION", "Negotiation"
        WON = "WON", "Closed Won"
        LOST = "LOST", "Closed Lost"

    account = models.ForeignKey(Account, on_delete=models.CASCADE, related_name="deals")
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="deals",
    )
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    stage = models.CharField(max_length=20, choices=Stage.choices, default=Stage.DISCOVERY)
    close_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.account.name} - ${self.amount} ({self.stage})"