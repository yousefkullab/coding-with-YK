from django.shortcuts import render
from django.http import JsonResponse, HttpResponse
import json
# Create your views here.
def trade_list(request):
    if request.method == "GET":
        return JsonResponse({
            "trades": [],
            "total": 0
        }, status=200)
def trade_detail(requset, trade_id):
    return HttpResponse(f"<h1>Trade_Id: {trade_id}</h1>")
    
def trade_not_found(request):
    return JsonResponse({
        "error": "Trade not found"
    }, status=404)

def trade_health(request):
    response = JsonResponse({ 
          "application": "Trading Journal"
        }, status=200)    
    response['X-App-Version'] = "1.0"
    return response

def create_trade(request):
    if request.method != "POST":
        return JsonResponse(
        {"error": "Method not allowed"},
        status=405
         )
    data = json.loads(request.body)
    symbol = data['symbol']
    entry_price = data['entry_price']
    quantity = data['quantity']

    return JsonResponse({
    'symbol': symbol,
    'entry_price':entry_price,
    'quantity':quantity
    }, status=201)