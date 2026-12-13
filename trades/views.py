from django.shortcuts import render
from django.http import JsonResponse
# Create your views here.

def trade_list(request):
    return JsonResponse(
        {
            "message": "Trading Journal API",
            "trades": []
        }
    )
