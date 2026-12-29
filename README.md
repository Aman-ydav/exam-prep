# Exam prep: MongoDB, Django and cluster computing

Study pages and tested practice code for a practical exam written on paper, plus viva questions.

## Start here
Open `index.html` in a browser. It works offline. `plan.html` is the 90-minute game plan.

| Folder | What is in it |
|---|---|
| `mongodb/` | basics, CRUD, schema and indexes, aggregation, Python and Jupyter, the question solved, viva |
| `django/` | setup, views and URLs, templates, forms, models, login, the question solved, viva |
| `cluster/` | Spark, Scala, RDDs, GraphX, Spark SQL, Kafka streaming, PySpark ML, solutions, viva |
| `practice/` | runnable code for all three |
| `assets/` | syllabus, practice questions, sample data, styles |
| `_build/` | the script that generates the pages (`python build.py`) |

## Run the practice code
```
# MongoDB (a local MongoDB server must be running)
pip install pymongo pandas matplotlib ipywidgets notebook
cd practice/mongo && python seed_data.py && jupyter notebook restaurant_dashboard.ipynb

# Django
pip install django
cd practice/django_restaurant && python manage.py migrate && python manage.py seed_orders && python manage.py runserver
```
`README.txt` has the full details. All names and numbers in the sample data are made up.
