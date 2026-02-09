# Evaluation Elasticsearch – Analyse de donnees e-commerce

## Contexte

Ce projet correspond a l evaluation du module Elasticsearch.
L objectif est de demontrer la capacite a indexer un jeu de donnees,
interroger Elasticsearch et produire des analyses et visualisations
pertinentes a des fins metier.

Le jeu de donnees utilise contient des avis clients sur des articles
de pret a porter feminin.

---

## Structure du projet

eval/
- Womens_Clothing.csv
- import_csv.py
- index_template.json
- eval_elastic.py
- q_2-1_request.json
- q_2-1_response.json
- q_2-2_request.json
- q_2-2_response.json
- q_2-3_request.json
- q_2-3_response.json
- q_2-4_request.json
- q_2-4_response.json
- q_2-5_request.json
- q_2-5_response.json
- q_2-6_request.json
- q_2-6_response.json
- q_3-1_request.json
- q_3-1_response.json
- q_3-2_request.json
- q_3-2_response.json
- q_4-1_request.json
- q_4-1_response.json
- q_4-2_request.json
- q_4-2_response.json
- q_4-3_request.json
- q_4-3_response.json
- q_4-4_request.json
- q_4-4_response.json
- q_5-1_request.json
- q_5-1_response.json
- q_5-2_request.json
- q_5-2_response.json
- dataviz/
- README.md

---

## Prerequis

- Docker
- Docker Compose
- Python 3
- Elasticsearch 7.17
- Kibana 7.17

---

## Lancement de l environnement

Depuis le dossier elasticsearch :

docker-compose up -d

Verification du cluster :

curl http://localhost:9200

Acces a Kibana :

http://localhost:5601

---

## Creation de l index

L index Elasticsearch est nomme eval.
Un mapping explicite a ete defini afin d assurer :

- champs keyword pour les agregations
- champs text pour la recherche plein texte
- types numeriques adaptes

Le mapping est sauvegarde dans le fichier index_template.json.

---

## Import des donnees

Le jeu de donnees CSV est importe dans Elasticsearch via le script :

python import_csv.py

---

## Execution des requetes

Les requetes d evaluation sont executees via le script :

python eval_elastic.py

Pour chaque question :
- la requete est sauvegardee dans un fichier q_x_request.json
- la reponse Elasticsearch est sauvegardee dans un fichier q_x_response.json

Les requetes correspondent strictement aux questions de l enonce.

---

## Analyse metier

Les conclusions metier des questions 5-3 et 5-4 sont basees sur :
- les notes moyennes par classe de produit
- l analyse des avis positifs et negatifs
- la repartition des produits par tranche d age

Les conclusions sont documentees directement dans le script Python
sous forme de commentaires explicatifs.

---

## Visualisations Kibana

Des visualisations ont ete realisees avec Kibana Lens, notamment :
- histogramme des ages
- repartition des classes de produits par tranche d age
- comparaison des volumes par categorie

Les captures d ecran sont disponibles dans le dossier dataviz.

---

## Conclusion

Ce projet met en evidence l utilisation d Elasticsearch pour
l analyse exploratoire, statistique et metier de donnees e-commerce,
ainsi que l interet de Kibana pour la visualisation des resultats.

