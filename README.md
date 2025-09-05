# 👥 Customer Segmentation & Personalization

## Overview
This Streamlit app generates **synthetic customer data** and uses **K-Means clustering** to segment customers based on:
- Spend
- Number of Bookings
- Recency (last activity)
- Preferred Category

## Features
- Auto-generated dataset (no need to upload data).
- K-Means clustering (3 segments).
- Scatter plot of Spend vs Bookings.
- Cluster-level summary statistics.
- Personalized recommendations for each segment.

## Run Locally
```bash
pip install -r requirements.txt
streamlit run app_segmentation.py
```

## Deployment
- Deploy directly to [Streamlit Cloud](https://streamlit.io/cloud) or [Hugging Face Spaces](https://huggingface.co/spaces).