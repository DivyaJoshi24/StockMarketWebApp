from django.shortcuts import render, redirect
from .models import Stock
from .forms import StockForm
from django.contrib import messages

# Create your views here.
def home(request):
	import requests
	import json

	if request.method == 'POST':
		ticker = request.POST['ticker']
		token = "dcohss9r01qi5fv66brgdcohss9r01qi5fv66bs0"
		base_url = "https://finnhub.io/api/v1"

		#1. Profile endpoint (Company name, ticker, market cap)
		api_request = requests.get(f"{base_url}/stock/profile2?symbol={ticker}&token={token}")
		#2. Price data (latestPrice, previousClose)
		quote_request = requests.get(f"{base_url}/quote?symbol={ticker}&token={token}")

		try:
			api = json.loads(api_request.content)
			profile = json.loads(quote_request.content)
			api.update(profile)
		
		except Exception as e:
			api = "Error..."

		return render(request, 'home.html', {'api': api})

	else:
		return render(request, 'home.html', {'ticker': "Enter a Ticker Symbol Above..."})

	
def about(request):
	return render(request, 'about.html', {})

def add_stock(request):
	import requests
	import json
	if request.method == 'POST':
		form = StockForm(request.POST or None)

		if form.is_valid():
			form.save()
			messages.success(request, ("Stock has been added!"))
			return redirect('add_stock')
	else:
		ticker = Stock.objects.all()
		output = []
		for ticker_item in ticker:
			token = "dcohss9r01qi5fv66brgdcohss9r01qi5fv66bs0"
			base_url = "https://finnhub.io/api/v1"

			#1. Profile endpoint (Company name, ticker, market cap)
			api_request = requests.get(f"{base_url}/stock/profile2?symbol={ticker_item}&token={token}")
			#2. Price data (latestPrice, previousClose)
			quote_request = requests.get(f"{base_url}/quote?symbol={ticker_item}&token={token}")

			try:
				api = json.loads(api_request.content)
				profile = json.loads(quote_request.content)
				api.update(profile)

				output.append(api)
		
			except Exception as e:
				api = "Error..."

		return render(request, 'add_stock.html', {'ticker': ticker, 'output': output})


def delete(request, stock_id):
	item = Stock.objects.get(pk=stock_id)
	item.delete()
	messages.success(request, ("Stock has been deleted!"))
	return redirect(delete_stock)

def delete_stock(request):
	ticker = Stock.objects.all()
	return render(request, 'delete_stock.html', {'ticker': ticker})
