Project Title: Python Web Scraping & Django Web Application

Website Scraped:
https://quotes.toscrape.com/

Requirements Covered:
✔ Scraped 10 pages using Python
✔ Fields: quote, author, tags, author_profile
✔ Data stored in CSV file
✔ Data stored in SQLite database
✔ Django web application displays all data
✔ Search and pagination added

--------------------------------------------------
⚙️ Technologies Used

Python 3
Requests
BeautifulSoup
Pandas
SQLite
Django
HTML & CSS

----------------------------------------------------

How to Run Project

1) Install Python (3.8+)

2) Install required libraries:
   pip install requests beautifulsoup4 pandas django

3) Run scraper:
   python scraper.py

   This generates:
   - quotes.csv
   - quotes.db

4) Open Django project:
   cd quotes_web

5) Apply migrations:
   python manage.py makemigrations
   python manage.py migrate

6) Import CSV data:
   python manage.py shell
   from quotes_app.import_csv import run
   run()
   exit()

7) Run server:
   python manage.py runserver

8) Open browser:
   http://127.0.0.1:8000/
