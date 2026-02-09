# Elasticsearch Ecommerce Analysis

## Overview

This project presents an end to end data analysis workflow using Elasticsearch and Kibana.
It is based on an ecommerce dataset containing product information and customer reviews
for womens clothing.

The goal of the project is to demonstrate how Elasticsearch can be used not only as a
search engine, but also as an analytics and decision support tool.

The project covers data ingestion, indexing, aggregation queries, business analysis,
and data visualization.

---

## Dataset

The dataset contains customer reviews and product metadata, including:
- product division, department and class
- customer age
- rating from 1 to 5
- free text review content
- recommendation indicator

This allows both quantitative analysis and qualitative analysis of customer feedback.

---

## Technical Stack

- Elasticsearch 7.17
- Kibana 7.17
- Python
- Docker
- Docker Compose

---

## Project Structure

eval/
- Womens_Clothing.csv
- import_csv.py
- index_template.json
- eval_elastic.py
- q_x_request.json
- q_x_response.json
- dataviz/

import_csv.py handles data ingestion into Elasticsearch.
index_template.json defines an explicit mapping adapted for analytics.
eval_elastic.py contains the Elasticsearch queries executed via the Python client.
q_x_request.json and q_x_response.json store queries and results for traceability.
dataviz contains Kibana visualization screenshots.

---

## Key Analyses

### Data Exploration
- Identification of unique values across divisions, departments and classes
- Dataset size evaluation
- Detection of missing or empty values

### Statistical Analysis
- Age distribution using custom ranges
- Average and median rating across the dataset
- Rating aggregation per product class

### Advanced Analysis
- Comparison between highly rated and poorly rated products
- Analysis of customer feedback content
- Identification of product categories associated with negative feedback

### Business Insights
- Core product categories with strong and stable customer satisfaction
- Product classes that should be prioritized in the catalog
- Categories that may require redesign or removal

---

## Visualizations

The analysis is complemented by Kibana Lens visualizations, including:
- customer age distribution
- average rating per product class
- dominant product classes by age segment

Screenshots are available in the dataviz directory.

---

## What This Project Demonstrates

- Practical use of Elasticsearch aggregations
- Ability to design a mapping adapted to analytics use cases
- End to end data workflow from ingestion to visualization
- Translation of raw data into actionable business insights
- Familiarity with containerized data environments

---

## Conclusion

This project illustrates how Elasticsearch can be leveraged as a scalable analytics
engine to explore data, extract customer insights and support business decision making
in an ecommerce context.
