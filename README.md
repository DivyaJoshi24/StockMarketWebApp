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
