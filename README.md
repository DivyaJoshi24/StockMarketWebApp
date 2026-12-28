# StockMarketWebApp
Stock Market Web App with Python and Django

**Build a Stock Market Web App with Python and Django:**

1) Download Sublime Text
2) Download Git Bash/ or use MAC Terminal

3) Install Python3
4) Create a virtual environment (where we can install the django later)
cd StockMarketApp
python3 -m pip install virtualenv
python3 install venv venv		-- this creates a new Directory with the name "venv" that contains all configuration files.
source venv/bin/activate  -- this activates the virtual environment in our project directory [StockMarketApp]

[to deactivate the venv -- source venv/bin/deactivate]

5) Install django inside the virtual environment:
python3 -m pip install django

{{Installing collected packages: sqlparse, asgiref, django}}

6) Start the project
django-admin startproject stocks		 --  this creates a new directory called "stocks" which contains "manage.py" file inside it.

python3 manage.py runserver -- this will start the Django webserver on port 8000
Open the Webserver using link: http://localhost:8000/
Explore Django admin area:  http://localhost:8000/admin		-- this needs username and password

++ To create the user and passwd, first we need to migrate the database:
In a new terminal, run the below command
python3 manage.py migrate

python3 manage.py createsuperuser
[User credentials: admin/admin]

7) The Coding part for Stock App:
- A lot of files are present inside "stocks" directory - init.py, settings.py, urls.py, admin.py [handles the admin area], views.py [for every web page, there should be a corresponding view]
- urls.py contains the URLs needed for the project. [/home, /admin]
- Everything is in an app in django - to create a new feature, a new app needs to be created.
- To create an app: 
python3 manage.py startapp quotes	 -- quotes is the name of the new app

(i) Include URLs:
- In the urls.py file for main "stocks" app, we need to add path and redirect towards the "quotes" app
`````Add the include keyword next to import and then add the path
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('quotes.urls')),   --- this line added
]
`````

(ii) Create Homepage Views and URLs:
- Whenever you create a new app, add it in settings.py file under "INSTALLED_APPS" section. Add the 'qoutes' app.
- Next, to create the actual web pages, create a "templates" dir inside "quotes". Add a "home.html" file inside "templates".
- Inside quotes>views.py, create a function for the home page. {User accessing home page, will send a request. This request is passed on to the home function and it returns something}. {'render' returns a new web page}
`````
def home(request):
	return render(request, 'home.html', {})
`````
- Now, add a new path for the home page in the quotes>urls.py, calling the views.home function.
`````
from django.urls import path
from . import views

urlpatterns = [
	path('', views.home, name="home"),
]
`````
(iii) Create About Us page (in the order):
- Create file : templates> about.html
- Create view(function for each page) in : quotes> views.py > def about()
````
def about(request):
	return render(request, 'about.html', {})
````
- Create a URL path in quotes> urls.py:
path('about.html', views.about, name="about"),

(iv) Extends base.html:
- Create a navigation bar, header, footer in a single file called "Base.html", and this can be called in every web page without recreating it again and again.
````
ABOVE<br/><br/>

{% block content %}
{% endblock %}

<br/><br/>
BELOW
````
- Modify the home.html file - add the following on top:
````
{% extends 'base.html' %}

{% block content %}
<h1>Hello World!</h1>
{% endblock %}
````
- Do the same with about.html page.
- Now whenever you want to change the header, footer {Above, Below} - just change this part in the base.html and it will reflect in all web pages that extend it.

(v) Bootstrap CSS and NAVBAR:
- Go to https://getbootstrap.com/ and copy the Starter template, and paste it in 'base.html' file.
- Add these lines under the body tag of the CSS code.
```
<body>
  	<div class="container">
  		<br/>
	    {% block content %}
	    {% endblock %}
	</div>
```
- Copy the 'navbar' from the website and paste it right under the body tag. Customize the navbar (background, title etc.)

(vi) Django links:
- From the urls.py, use the name attribute for the path, inside the base.html file href:
href="{% url 'home' %}"
href="{% url 'about' %}"

(vii) Stock API and Connect to the API:
- Go to https://finnhub.io and get a publishable API key. Also check the API documentation.
- To connect to a 3rd parti API, we need "requests" and "json" because APIs return text that can be deciphered with JSON format.
- In views.py, under def home(), import requests and json.
{Since requests doesn't exist already in python, download it manually in the venv : python3 -m pip install requests}
- Create a request (for eg, Apple stock aapl) and perform Error handling. Add "api": api in the render home.html page. This will show the API in the Home page. Below is updated views.py function:
````
def home(request):
	import requests
	import json

	api_request = requests.get("https://finnhub.io/api/v1/stock/profile2?symbol=AAPL&token=dcohss9r01qi5fv66brgdcohss9r01qi5fv66bs0")

	try:
		api = json.loads(api_request.content)
	except Exception as e:
		api = "Error..."

	return render(request, 'home.html', {'api': api})
````

- Now go to home.html and add the line {{ api }} -- this starts showing the JSON content in the Home page.

(viii) API For loop:
- The JSON data is in a dictionary format {key:value pair separated by commas}.
- To access a single key's value, replace the line {{ api }} with {{ api.keyName }} in home.html file.
- Replace {{ api }} with below code in the home.html file:

{% if api %} 
	{% if api == "Error..." %}
		There was a problem with your ticker symbol, please try again...
	{% else %}
		{% for key,value in api.items %}
			{{ key }}: {{ value }}<br/>
		{% endfor %}

	{% endif %}
{% endif %}

(ix) Format API results:
- Update the views.py file to extract 2 different APIs for profile info as well as metric info of the Apple stock and merge both together:
````
def home(request):
	import requests
	import json

	ticker = "AAPL"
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
````
- Extract only the relevant parameters by replacing the loop in home.html file :
````
{% else %}
		<h1>{{ api.name }}</h1><br/>
		
		Latest Price: ${{ api.c }}<br/>
		Previous Close: {{ api.pc }}<br/>
		Market Cap: {{ api.marketCapitalization }}<br/>
		Day High/ Low: {{ api.h }} / {{ api.l }}<br/>
		Price Change : {{ api.d }} / {{ api.dp }}<br/>
	{% endif %}
````

(x) Search function (Form) in the NavBar:
- Add the block {% csrf_token %} under the search form title. This is mandatory for all forms in Django.
- Customize the Search button, and change its title to "Stock Quote" and method to "POST". Add a "name" attribute and set it to "ticker". 
Whatever user searches is stored in variable ticker, which we can then pass to the views.py file and return data for that ticker by creating API request for that ticker.
````
<form action="{% url 'home' %}" class="form-inline my-2 my-lg-0" method="POST">
      {% csrf_token %}
      <input class="form-control mr-sm-2" type="search" placeholder="Get Stock Quote" aria-label="Search" name="ticker">
      <button class="btn btn-outline-secondary my-2 my-sm-0" type="submit">Stock Quote</button>
    </form>
```` 
- In the views.py file, create an if else statement, if request.method is POST, then send the information.
````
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
````
- Also add a small block on top of the home.html file to display the ticker:
````
{% if ticker %}
	{{ ticker }}
{% endif %}
````
** Enter ticker in capital letters in the search bar, as Finnhub's /quote endpoint requires uppercase ticker symbols, whereas /stock/profile2 accepts lowercase.

(xi) Add Stock page:
- To store the stocks in a database, create a new page add_stock.html under templates. Then add the path to it under urls.py. Also, in base.html, create a list item (li) in the navbar for Add Stock.
- Define a function/view in views.py:
def add_stock(request):
	return render(request, 'add_stock.html', {})

(xii) Design the database - Stock Class Model:
- Creating a database in django is 2 step process - first create the model, then migrate/push it to database.
- Define the Stock Class in quotes > models.py:
````
class Stock(models.Model):
	ticker = models.CharField(max_length=10)

	def __str__(self):
		return self.ticker
````
- Then push it using : python3 manage.py makemigrations and python3 manage.py migrate
- Now add the model to Admin Area: quotes > admin.py 
````
from .models import Stock
admin.site.register(Stock)
````
- Now, you can navigate to the admin page : localhost:8000/admin - where you can add/delete Stocks.
	
(xiii) Output database to webpage:
- We want to provide the database item details in the Website itself and not the admin page. Modify the quotes > views.py file:
````
from .models import Stock
def add_stock(request):
	ticker = Stock.objects.all()
	return render(request, 'add_stock.html', {'ticker': ticker)
````
- Modify templates > add_stock.html page:
````
<h1>Add Stock...</h1>
<br/>
{% for item in ticker %}
	{{ item }}<br/>
{% endfor %}
````

(xiv) Add Stock ticker to Database:
- To provide the functionality to add new tickers from the Add Stock page, add the "search bar" to add_stock.html:
````
	<form action="{% url 'add_stock' %}" class="form-inline my-2 my-lg-0" method="POST">
      {% csrf_token %}
      <input class="form-control mr-sm-2" type="search" placeholder="Get Stock Quote" aria-label="Search" name="ticker">
      <button class="btn btn-outline-secondary my-2 my-sm-0" type="submit">Stock Quote</button>
    </form>
````
- Modify quotes > views.py :
from .forms import StockForm
from django.contrib import messages

def add_stock(request):
	if request.method == 'POST':
		form = StockForm(request.POST or None)

		if form.is_valid():
			form.save()
			messages.success(request, ("Stock has been added!"))
			return redirect('add_stock')
	else:
		ticker = Stock.objects.all()
		return render(request, 'add_stock.html', {'ticker': ticker})

- Create a new file under quotes > forms.py to add the Form:
````
from django import forms
from .models import Stock

class StockForm(forms.ModelForm):
	class Meta:
		model = Stock
		fields = ["ticker"]
````
- Now you can directly add stocks from Web page add_stock.html page, instead of admin dashboard.

(xv) Delete Stocks from Database:
- We only have one item in database, i.e ticker. But every ticker also has an ID. {{ item.id }}
- Define a new function delete in quotes > views.py where we can fetch items using primary key (pk):
def delete(request, stock_id):
	item = Stock.objects.get(pk=stock_id)
	item.delete()
	messages.success(request, ("Stock has been deleted!"))
	return redirect(add_stock)
- Modify templates > add_stock.html:
{% for item in ticker %}
	{{ item }} - <a href="{% url 'delete' item.id%}">Delete Stock<a/> <br/>
{% endfor %}

- Add a URL path in quotes > urls.py:
	path('delete/<stock_id>', views.delete, name="delete"),

(xvi) Django Messages:
- Update the following part in the base.html file which will pop up messages on the website when we add or delete a stock:
````
{% if messages %}
          {% for message in messages %}
              <div class="alert alert-warning 
              alert-dismissable" role="alert">
                <button class="close" data-dismiss="alert">
                    <small><sup>x</sup></small>
                </button>
                {{ message }}
              </div><br/>
          {% endfor %}
      {% endif %}
````

(xvii) Table Introduction:
- We need a way to show information of the added tickers/stocks. The value for stocks attributes that we are showing on the home page can be organised into a table.
- Get table code from getbootstrap.com and copy into add_stock.html. Added 7 columns for the stock details, including 1 for Delete option.
- Added database data to the Table, for that merge the previous loop to display ticker info with the table rows.
- Next, connect to the API to pull in actual details for each stock and display in the table. For this, modify the add_stock view in views.py to create a loop where you can fetch details via API for each ticker. It also stores each API result in a python list called "output".
- Next is to display the 'output' list on the screen. Loop on the items in this list, and inside create rows for each ticker.
````` add_stock.html:
<table class="table table-striped table-bordered table-hover">
  <thead class="thead-dark">
    <tr>
      <th scope="col">Company Name</th>
      <th scope="col">Stock Price</th>
      <th scope="col">Previous Close</th>
      <th scope="col">Market Cap</th>
      <th scope="col">Day High/ Low</th>
      <th scope="col">Price Change</th>
      <th scope="col">Delete Stock</th>
    </tr>
  </thead>
  <tbody>

 {% if ticker %} 	
    {% for list_item in output %}
    	 <tr>
			<th scope="row">{{ list_item.name }}</th>
			<td>${{ list_item.c }}</td>
			<td>${{ list_item.pc }}</td>
			<td>${{ list_item.marketCapitalization }}</td>
			<td>${{ list_item.h }} / ${{ list_item.l }}</td>
			<td>{{ list_item.d }} / {{ list_item.dp }}</td>
			<td><a href="/">Delete Stock<a/></td>
		</tr>
	{% endfor %}
{% endif %}    
  </tbody>
</table>
````
```` views.py:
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
````
(xviii) Delete buttons:
- We want to remove the delete stock option from Add stock page, so we will create a new Delete page.
- Create a new file templates > delete_stock.html
- Change the Delete stock from link to a button by getting button code from getbootstrap:

````
{% extends 'base.html' %}
{% block content %}

<h1>Delete Stock</h1>
<br/><br/>

{% if ticker%}
	{% for item in ticker %}
		<a href="{% url 'delete' item.id%}" class="btn btn-secondary">
			Delete {{ item }}<a/> <br/><br/>
	{% endfor %}
{% else %}
	You don't have any stocks...
{% endif %}

{% endblock %}

````
- Add a path in urls.py:
path('delete_stock.html', views.delete_stock, name="delete_stock"),
- Now we need a view for delete in views.py:
def about(request):
	return render(request, 'delete_stock.html', {})
- Go to Base file and add a new division in the navbar:
	<li class="nav-item">
        <a class="nav-link" href="{% url 'delete_stock' %}">Delete Stock</a>
      </li>
  
8) Version Control (Pushing the app code to Github):
- From the terminal, deactivate the venv : deactivate
- 

