
from decimal import Decimal

from django.core.management.base import BaseCommand
from django.utils import timezone

from trades.models import (
    User,
    Account,
    Asset,
    Strategy,
    Trade,
    TradeAudit,
)


class Command(BaseCommand):
    help = "Populate the database with sample trading data"

    def handle(self, *args, **options):

        # 1. Create User
        user, created = User.objects.get_or_create(
            username="demo_trader",
            defaults={
                "email": "demo@example.com",
                "first_name": "Demo",
                "last_name": "Trader",
            }
        )

        if created:
            user.set_password("DemoPass123!")
            user.save()

        self.stdout.write(self.style.SUCCESS("User ready"))

        # 2. Create Accounts
        account1, _ = Account.objects.get_or_create(
            user=user,
            account_name="Main Account",
            defaults={
                "balance": Decimal("10000.00"),
                "currency": "USD",
            }
        )

        account2, _ = Account.objects.get_or_create(
            user=user,
            account_name="Crypto Account",
            defaults={
                "balance": Decimal("5000.00"),
                "currency": "USD",
            }
        )

        # 3. Create Assets
        assets_data = [
            {
                "symbol": "BTCUSD",
                "name": "Bitcoin",
                "asset_type": Asset.AssetType.CRYPTO,
            },
            {
                "symbol": "ETHUSD",
                "name": "Ethereum",
                "asset_type": Asset.AssetType.CRYPTO,
            },
            {
                "symbol": "AAPL",
                "name": "Apple Inc.",
                "asset_type": Asset.AssetType.STOCK,
            },
            {
                "symbol": "EURUSD",
                "name": "Euro / US Dollar",
                "asset_type": Asset.AssetType.FOREX,
            },
        ]

        assets = {}

        for data in assets_data:
            asset, _ = Asset.objects.get_or_create(
                symbol=data["symbol"],
                defaults=data,
            )
            assets[data["symbol"]] = asset

        # 4. Create Strategies
        breakout, _ = Strategy.objects.get_or_create(
            user=user,
            strategy_name="Breakout Strategy",
            defaults={
                "description": "Trading support and resistance breakouts"
            }
        )

        trend_following, _ = Strategy.objects.get_or_create(
            user=user,
            strategy_name="Trend Following",
            defaults={
                "description": "Following established market trends"
            }
        )

        # 5. Create Trades
        trades_data = [
            {
                "reference": "BTC-001",
                "account": account2,
                "asset": assets["BTCUSD"],
                "strategy": breakout,
                "trade_type": Trade.TradeType.BUY,
                "status": Trade.Status.CLOSED,
                "entry_price": Decimal("95000.00000"),
                "exit_price": Decimal("98000.00000"),
                "quantity": Decimal("0.01000"),
                "closed": True,
            },
            {
                "reference": "ETH-001",
                "account": account2,
                "asset": assets["ETHUSD"],
                "strategy": trend_following,
                "trade_type": Trade.TradeType.BUY,
                "status": Trade.Status.OPEN,
                "entry_price": Decimal("3200.00000"),
                "exit_price": None,
                "quantity": Decimal("1.50000"),
                "closed": False,
            },
            {
                "reference": "AAPL-001",
                "account": account1,
                "asset": assets["AAPL"],
                "strategy": trend_following,
                "trade_type": Trade.TradeType.BUY,
                "status": Trade.Status.CLOSED,
                "entry_price": Decimal("220.00000"),
                "exit_price": Decimal("230.00000"),
                "quantity": Decimal("10.00000"),
                "closed": True,
            },
            {
                "reference": "EUR-001",
                "account": account1,
                "asset": assets["EURUSD"],
                "strategy": breakout,
                "trade_type": Trade.TradeType.SELL,
                "status": Trade.Status.OPEN,
                "entry_price": Decimal("1.08500"),
                "exit_price": None,
                "quantity": Decimal("1000.00000"),
                "closed": False,
            },
        ]

        for data in trades_data:
            reference = data["reference"]
            closed = data["closed"]

            trade, created = Trade.objects.get_or_create(
                account=data["account"],
                asset=data["asset"],
                notes=f"Seed trade {reference}",
                defaults={
                    "strategy": data["strategy"],
                    "trade_type": data["trade_type"],
                    "status": data["status"],
                    "entry_price": data["entry_price"],
                    "exit_price": data["exit_price"],
                    "quantity": data["quantity"],
                    "opened_at": timezone.now(),
                    "closed_at": timezone.now() if closed else None,
                    "notes": f"Seed trade {reference}",
                }
            )

            if created:
                TradeAudit.objects.get_or_create(
                    trade=trade,
                    action=TradeAudit.Action.CREATED,
                )

        self.stdout.write(
            self.style.SUCCESS("Sample trading data created successfully!")
        )
