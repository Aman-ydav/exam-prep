"""Builds every HTML page.   Run:  python build.py     (needs: pip install django mongomock pymongo pandas matplotlib ipywidgets)"""
from lib import *
import p_home, p_mongo_a, p_mongo_b, p_mongo_combined, p_django_a, p_django_b, p_django_combined, p_django_practice_set, p_django_boilerplate, p_cluster_a, p_cluster_b

write("index.html", "Home", "home", p_home.home())
write("plan.html", "Exam game plan", "plan", p_home.plan())
M = {"m1-basics": p_mongo_a.m1, "m2-crud": p_mongo_a.m2, "m3-schema": p_mongo_a.m3, "m4-aggregation": p_mongo_a.m4,
     "m5-python-jupyter": p_mongo_b.m5, "m6-practical": p_mongo_combined.m6_practical, "m7-viva": p_mongo_combined.m7_viva}
D = {"d1-setup": p_django_a.d1, "d2-views-urls": p_django_a.d2, "d3-templates": p_django_a.d3, "d4-forms": p_django_a.d4,
     "d5-models": p_django_b.d5, "d6-auth": p_django_b.d6, "d7-practical": p_django_combined.d7_practical, "d8-viva": p_django_combined.d8_viva,
     "d9-practice-set": p_django_practice_set.d9_practice_set, "d10-boilerplate": p_django_boilerplate.d10_boilerplate}
for slug, title, _ in MONGO:
    write(f"mongodb/{slug}.html", title, "mongo", M[slug](), slug)
for slug, title, _ in DJANGO:
    write(f"django/{slug}.html", title, "django", D[slug](), slug)
C = {"c1-spark-basics": p_cluster_a.c1, "c2-scala": p_cluster_a.c2, "c3-rdd": p_cluster_a.c3, "c4-graphx": p_cluster_a.c4,
     "c5-spark-sql": p_cluster_b.c5, "c6-kafka-streaming": p_cluster_b.c6, "c7-spark-ml": p_cluster_b.c7, "c8-exam-solutions": p_cluster_b.c8, "c9-viva": p_cluster_b.c9}
for slug, title, _ in CLUSTER:
    write(f"cluster/{slug}.html", title, "cluster", C[slug](), slug)
