# Zippto Night Owl — Night Delivery Business Analysis

**Project Status:** Analysis completed | Dashboard deployed

## Project Overview
An end-to-end data analytics project evaluating the business performance and profitability of a 10-minute grocery delivery platform operating between midnight and 4 AM across four Indian cities.

## Business Objectives
- Compare daytime and nighttime order performance.
- Evaluate contribution margins and operating costs.
- Identify city-wise profitability differences.
- Analyze customer repeat behaviour and refunds.
- Evaluate the free-delivery experiment.
- Develop data-driven business recommendations.

## Tools & Technologies
- Python, Pandas, NumPy
- Google Colab, Jupyter Notebook
- Matplotlib, Seaborn, Plotly
- Streamlit
- GitHub

## Key Findings
- 316,981 delivered orders across the dataset.
- 173,726 delivered orders since the night-service launch.
- 29,343 night orders.
- Night contribution margin: **−₹668,313.43**.
- Night contribution margin per order: **−₹22.78**.
- Day contribution margin per order: **₹97.17**.
- Free delivery increased night-order frequency by approximately **14.85%**, while reducing variable contribution per assigned customer.

## Experiment Analysis
The free-delivery experiment was evaluated using conversion, order frequency, average order value and variable contribution per assigned customer, with statistical significance testing and confidence intervals.

## Project Deliverables
1. Data cleaning and quality analysis.
2. Exploratory data analysis and business insights.
3. Unit economics and contribution-margin analysis.
4. Experiment evaluation.
5. Interactive Streamlit dashboard.
6. Business recommendations and CFO report.

## Dashboard
[Open Live Streamlit Dashboard](https://zippto-night-owl-night-delivery-analysis-flwkuj9ifptj7549ljeum.streamlit.app/)

Upload `zippto_dashboard_data_final.csv` to explore the dashboard.

## Repository Contents
- `Zippto_Night_Owl_Analysis.ipynb` — analysis notebook.
- `app.py` — Streamlit dashboard.
- `requirements.txt` — application dependencies.
- `README.md` — project documentation.

## Limitations
The contribution-margin analysis uses the supplied cost assumptions. The experiment's shared fixed store costs are excluded from treatment-group variable contribution comparisons because they are common operating costs.

## Author
Pallavi Singh
