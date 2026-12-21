
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings
from django.db.models import Q
from django.utils import timezone


# 1. User
class User(AbstractUser):
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.username


# 2. Account
class Account(models.Model):
    account_name = models.CharField(max_length=100)

    balance = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=0
    )

    currency = models.CharField(
        max_length=3,
        default="USD"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="accounts"
    )

    def __str__(self):
        return f"{self.account_name} - {self.user.username}"


# 3. Asset
class Asset(models.Model):

    class AssetType(models.TextChoices):
        STOCK = "STOCK", "Stock"
        FOREX = "FOREX", "Forex"
        CRYPTO = "CRYPTO", "Crypto"
        COMMODITY = "COMMODITY", "Commodity"
        INDEX = "INDEX", "Index"

    symbol = models.CharField(
        max_length=20,
        unique=True
    )

    name = models.CharField(max_length=100)

    asset_type = models.CharField(
        max_length=30,
        choices=AssetType.choices
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.symbol


# 4. Strategy
class Strategy(models.Model):
    strategy_name = models.CharField(max_length=100)

    description = models.TextField(
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="strategies"
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "strategy_name"],
                name="unique_user_strategy"
            )
        ]

    def __str__(self):
        return self.strategy_name


# 5. Trade
class Trade(models.Model):

    class TradeType(models.TextChoices):
        BUY = "BUY", "Buy"
        SELL = "SELL", "Sell"

    class Status(models.TextChoices):
        OPEN = "OPEN", "Open"
        CLOSED = "CLOSED", "Closed"

    trade_type = models.CharField(
        max_length=10,
        choices=TradeType.choices
    )

    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.OPEN
    )

    entry_price = models.DecimalField(
        max_digits=15,
        decimal_places=5
    )

    exit_price = models.DecimalField(
        max_digits=15,
        decimal_places=5,
        null=True,
        blank=True
    )

    quantity = models.DecimalField(
        max_digits=15,
        decimal_places=5
    )

    opened_at = models.DateTimeField(default=timezone.now)

    closed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    notes = models.TextField(blank=True)

    account = models.ForeignKey(
        Account,
        on_delete=models.CASCADE,
        related_name="trades"
    )

    asset = models.ForeignKey(
        Asset,
        on_delete=models.PROTECT,
        related_name="trades"
    )

    strategy = models.ForeignKey(
        Strategy,
        on_delete=models.SET_NULL,
        related_name="trades",
        null=True,
        blank=True
    )

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=Q(entry_price__gt=0),
                name="check_entry_price"
            ),
            models.CheckConstraint(
                condition=Q(exit_price__isnull=True) |
                          Q(exit_price__gt=0),
                name="check_exit_price"
            ),
            models.CheckConstraint(
                condition=Q(quantity__gt=0),
                name="check_quantity"
            ),
            models.CheckConstraint(
                condition=(
                    Q(
                        status="OPEN",
                        exit_price__isnull=True,
                        closed_at__isnull=True
                    ) |
                    Q(
                        status="CLOSED",
                        exit_price__isnull=False,
                        closed_at__isnull=False
                    )
                ),
                name="check_trade_closure"
            )
        ]

    def __str__(self):
        return f"{self.trade_type} {self.asset.symbol}"


# 6. Trade Audit
class TradeAudit(models.Model):

    class Action(models.TextChoices):
        CREATED = "CREATED", "Created"
        UPDATED = "UPDATED", "Updated"
        CLOSED = "CLOSED", "Closed"
        DELETED = "DELETED", "Deleted"

    trade = models.ForeignKey(
        Trade,
        on_delete=models.CASCADE,
        related_name="audit_logs"
    )

    action = models.CharField(
        max_length=50,
        choices=Action.choices
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.trade_id} - {self.action}"
