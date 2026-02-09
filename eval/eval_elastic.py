#! /usr/bin/python
from elasticsearch import Elasticsearch
import json
import warnings

warnings.filterwarnings("ignore")

# Connexion au cluster
client = Elasticsearch(hosts="http://localhost:9200")

question_number = "2-1"

query = {
  "size": 0,
  "aggs": {
    "unique_divisions": {
      "cardinality": {
        "field": "Division Name"
      }
    }
  }
}

question_number = "2-2"

query = {
  "size": 0,
  "aggs": {
    "unique_departments": {
      "cardinality": {
        "field": "Department Name"
      }
    }
  }
}

question_number = "2-3"

query = {
  "size": 0,
  "aggs": {
    "unique_classes": {
      "cardinality": {
        "field": "Class Name"
      }
    }
  }
}

question_number = "2-4"

query = {
  "size": 0,
  "track_total_hits": True
}

question_number = "2-5"

query = {
  "size": 0,
  "aggs": {
    "by_division": {
      "terms": {
        "field": "Division Name"
      },
      "aggs": {
        "by_department": {
          "terms": {
            "field": "Department Name"
          }
        }
      }
    }
  }
}

question_number = "2-6"

query = {
  "size": 0,
  "aggs": {
    "departments": {
      "terms": {
        "field": "Department Name"
      }
    }
  }
}

question_number = "3-1"

query = {
  "size": 0,
  "query": {
    "bool": {
      "should": [
        {
          "bool": {
            "must_not": {
              "exists": {
                "field": "Division Name"
              }
            }
          }
        },
        {
          "term": {
            "Division Name": ""
          }
        }
      ]
    }
  }
}

question_number = "3-2"

query = {
  "size": 0,
  "query": {
    "bool": {
      "must_not": {
        "exists": {
          "field": "Age"
        }
      }
    }
  }
}

question_number = "4-1"

query = {
  "size": 0,
  "aggs": {
    "age_histogram": {
      "histogram": {
        "field": "Age",
        "interval": 20
      }
    }
  }
}

question_number = "4-2"

query = {
  "size": 0,
  "aggs": {
    "rating_stats": {
      "stats": {
        "field": "Rating"
      }
    },
    "rating_median": {
      "percentiles": {
        "field": "Rating",
        "percents": [50]
      }
    }
  }
}

question_number = "4-3"

query = {
  "size": 0,
  "aggs": {
    "by_class": {
      "terms": {
        "field": "Class Name",
        "size": 30
      },
      "aggs": {
        "average_rating": {
          "avg": {
            "field": "Rating"
          }
        }
      }
    }
  }
}

question_number = "4-4"

query = {
  "size": 0,
  "aggs": {
    "age_histogram": {
      "histogram": {
        "field": "Age",
        "interval": 20
      },
      "aggs": {
        "top_classes": {
          "terms": {
            "field": "Class Name",
            "size": 5
          }
        }
      }
    }
  }
}

question_number = "5-1"

query = {
  "size": 0,
  "query": {
    "range": {
      "Rating": {
        "gte": 4
      }
    }
  },
  "aggs": {
    "top_terms": {
      "terms": {
        "field": "Review Text.keyword",
        "size": 10
      }
    }
  }
}

question_number = "5-2"

query = {
  "size": 0,
  "query": {
    "range": {
      "Rating": {
        "lte": 2
      }
    }
  },
  "aggs": {
    "top_terms": {
      "terms": {
        "field": "Review Text.keyword",
        "size": 10
      }
    }
  }
}

# Analyse métier basée sur :
# - agrégations des notes par classe (Q4-3)
# - analyse des avis positifs et négatifs (Q5-1 / Q5-2)
# - répartition des classes par tranche d’âge (Q4-4)

# Q5-3 – Produits à conserver en priorité
question_number = "5-3"

# Les produits à conserver en priorité dans le catalogue sont les catégories Dresses, Knits, Blouses, Jeans et Jackets,
# car elles présentent des volumes de vente élevés, des notes moyennes supérieures à 4 et une forte présence transversale
# sur toutes les tranches d’âge. Les avis clients associés sont majoritairement positifs et mettent en avant la qualité,
# le confort et la satisfaction globale, ce qui en fait des piliers stables du catalogue.

# Q5-4 – Produits à éviter ou à surveiller
question_number = "5-4"

# Les produits sur lesquels le client ne devrait pas investir en priorité sont les catégories Trend et les classes à très
# faible volume, car elles présentent des notes moyennes plus faibles et des avis négatifs récurrents. Les critiques
# portent principalement sur des problèmes de coupe, de taille et de qualité perçue, indiquant un risque accru
# d’insatisfaction client et un impact négatif potentiel sur l’image de marque.


# Exécution de la requête
response = client.search(index="eval", body=query)

# Sauvegarde de la réponse
with open("./eval/{}.json".format("q_" + question_number + "_response"), "w") as f:
    json.dump(dict(response), f, indent=2)

# Sauvegarde de la requête
with open("./eval/{}.json".format("q_" + question_number + "_request"), "w") as f:
    json.dump(query, f, indent=2)
