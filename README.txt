EXAM PREP  -  MongoDB + Django  (practical exam on paper + viva)
=================================================================

START HERE:  double-click  index.html   (opens in your browser, works offline)

What is inside
--------------
index.html              Home: your exam in one picture, study path, progress, syllabus map
plan.html               The 90-minute game plan, timer, paper tips, printable cheat sheets
mongodb/   (8 pages)    basics -> CRUD -> schema/indexes -> aggregation -> Python/Jupyter
                        -> THE EXAM QUESTION SOLVED -> viva questions
                        -> syllabus extras (BSON practice, case studies, AI, production, recap)
django/    (8 pages)    setup -> views/URLs -> templates -> forms/CSRF -> models/ORM/admin
                        -> login/sessions -> THE EXAM QUESTION SOLVED -> viva questions
cluster/    (9 pages)   Spark -> Scala -> RDDs -> GraphX -> Spark SQL -> Kafka/Streaming -> PySpark ML
                        -> YOUR PRACTICE QUESTIONS SOLVED -> viva questions
practice/mongo/         seed_data.py, restaurant_dashboard.ipynb (all 8 tasks), paper_version.py,
                        variations.py, ai_demo.py, test_dashboard.py
practice/django_restaurant/   a complete Django website for the same problem (8 tests pass)
practice/cluster/       Scala, Spark (RDD, GraphX, SQL), PySpark ML + streaming, Kafka producer/consumer
assets/cluster/         your own syllabus + practice questions (used to build the cluster lessons)
assets/                 style, animations, sample data, your exam question photo
_build/                 the script that makes the pages (only needed if you want to edit them)

Run the MongoDB practice
------------------------
  pip install pymongo pandas matplotlib ipywidgets notebook
  cd practice/mongo
  python seed_data.py                  (MongoDB must be running)
  jupyter notebook restaurant_dashboard.ipynb

Run the Django practice
-----------------------
  pip install django
  cd practice/django_restaurant
  python manage.py migrate
  python manage.py seed_orders
  python manage.py createsuperuser     (only for /admin/ and the Add-order page)
  python manage.py runserver           then open http://127.0.0.1:8000/
  python manage.py test                runs the 8 automatic tests

Rebuild the pages after editing the content in _build/
-------------------------------------------------------
  pip install django mongomock pymongo pandas matplotlib ipywidgets scikit-learn
  cd _build
  python build.py
