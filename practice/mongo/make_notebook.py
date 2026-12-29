"""Turns restaurant_dashboard.py (cells marked with '# %%') into restaurant_dashboard.ipynb"""
import json, re

text = open("restaurant_dashboard.py", encoding="utf-8").read()
chunks = re.split(r"^# %%(.*)$", text, flags=re.M)      # ['', ' [markdown]', body, '', body, ...]
cells = []
for tag, body in zip(chunks[1::2], chunks[2::2]):
    body = body.strip("\n")
    if "[markdown]" in tag:
        lines = [l[2:] if l.startswith("# ") else l.lstrip("#") for l in body.split("\n")]
        cells.append({"cell_type": "markdown", "id": f"cell-{len(cells)}", "metadata": {}, "source": [l + "\n" for l in lines[:-1]] + [lines[-1]]})
    else:
        lines = body.split("\n")
        cells.append({"cell_type": "code", "id": f"cell-{len(cells)}", "metadata": {}, "execution_count": None, "outputs": [],
                      "source": [l + "\n" for l in lines[:-1]] + [lines[-1]]})
nb = {"cells": cells, "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
      "language_info": {"name": "python"}}, "nbformat": 4, "nbformat_minor": 5}
json.dump(nb, open("restaurant_dashboard.ipynb", "w", encoding="utf-8"), indent=1)
print("wrote restaurant_dashboard.ipynb with", len(cells), "cells")
