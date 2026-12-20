from django.urls import path
from . import views

urlpatterns = [
    path("trades/", views.trade_list, name="trade-list"),
    path("trades/<int:trade_id>/", views.trade_detail, name="trade-detail"),
    path("not-found/", views.trade_not_found, name="trade-no-found"),
    path("trade-health/", views.trade_health, name="trade-health")

]
