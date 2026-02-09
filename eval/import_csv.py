import csv
from elasticsearch import Elasticsearch
import warnings

warnings.filterwarnings("ignore")

client = Elasticsearch(hosts="http://localhost:9200")

with open("Womens_Clothing.csv", newline="", encoding="utf-8") as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        # Conversion des types
        row["Clothing ID"] = int(row["Clothing ID"]) if row["Clothing ID"] else None
        row["Age"] = int(row["Age"]) if row["Age"] else None
        row["Rating"] = int(row["Rating"]) if row["Rating"] else None
        row["Recommended IND"] = bool(int(row["Recommended IND"])) if row["Recommended IND"] else None
        row["Positive Feedback Count"] = int(row["Positive Feedback Count"]) if row["Positive Feedback Count"] else None

        client.index(index="eval", document=row)
