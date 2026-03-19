# 🇿🇼 ZimFooty Data & Analytics Platform

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/scikit--learn-%23F7931E.svg?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Power BI](https://img.shields.io/badge/power_bi-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)

## 📌 Project Overview
The **ZimFooty Platform** is an end-to-end data systems and machine learning architecture designed to modernize the tracking, analysis, and prediction of Zimbabwean Premier Soccer League (ZPSL) statistics.

Recognizing a distinct lack of centralized, programmatic data infrastructure in Zimbabwean domestic football, this project engineers a proprietary data pipeline from the ground up—moving from raw web extraction to cloud storage, predictive modeling, and business intelligence visualization.

## 🏗️ Systems Architecture

The platform operates across a five-phase pipeline:

1. **Extraction (Web Scraping):** Automated Python scripts (`BeautifulSoup`, `Requests`) bypass basic security protocols to extract unstructured historical and live match data from digital sports publications.
2. **Storage (Cloud Relational Database):** A 3rd Normal Form (3NF) relational database hosted on **Neon (Serverless AWS PostgreSQL)** ensures data integrity, utilizing primary/foreign key constraints across `Teams`, `Stadiums`, and `Matches`.
3. **Analytics (Pandas):** Live SQL-to-Pandas bridges extract cloud data for automated feature engineering (e.g., dynamically calculating club age and rolling form).
4. **Machine Learning (Predictive Engine):** A `RandomForestClassifier` trained via `scikit-learn` analyzes historical match data to predict the outcome (Win/Draw/Loss) of upcoming fixtures like the Harare Derby.
5. **Business Intelligence (Power BI):** A live-connected, dark-mode mobile-optimized Power BI dashboard visualizes custom DAX metrics, stadium capacities, and simulated goal distributions.

## ⚙️ Repository Structure

```text
├── scrapers/
│   ├── phase1_scraper.py      # Automated data extraction pipeline
├── database/
│   ├── phase2_db_setup.sql    # DDL scripts for 3NF architecture
│   ├── phase2_seed_data.py    # Automated cloud database seeding
├── analytics/
│   ├── phase3_analytics.py    # Pandas extraction and feature engineering
│   ├── phase4_ml_engine.py    # Scikit-learn Random Forest predictive model
├── dashboard/
│   ├── zimfooty_ui.pbix       # Power BI Dashboard file
└── README.md
