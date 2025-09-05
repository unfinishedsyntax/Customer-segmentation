import streamlit as st
import pandas as pd
import random
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

st.set_page_config(page_title="Customer Segmentation", page_icon="👥", layout="wide")

# Generate synthetic customer data
@st.cache_data
def generate_customers(n=500):
    categories = ["Cleaning", "Repair", "Beauty", "Plumbing"]
    data = []
    for i in range(n):
        spend = random.randint(200, 5000)
        bookings = random.randint(1, 20)
        recency = random.randint(1, 60)
        pref = random.choice(categories)
        data.append([i+1, spend, bookings, pref, recency])
    return pd.DataFrame(data, columns=["CustomerID", "Spend", "Bookings", "PreferredCategory", "RecencyDays"])

df = generate_customers()

# K-Means clustering
X = df[["Spend", "Bookings"]]
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df["Cluster"] = kmeans.fit_predict(X)

# Recommendations
def recommend(cluster, category):
    if cluster == 0:
        return f"Premium {category} package with loyalty benefits"
    elif cluster == 1:
        return f"Discounted offers in {category}"
    else:
        return f"Basic {category} services + free trial add-on"

df["Recommendation"] = df.apply(lambda row: recommend(row["Cluster"], row["PreferredCategory"]), axis=1)

# Streamlit UI
st.title("👥 Customer Segmentation & Personalization")
st.markdown("Synthetic customer dataset auto-generated & segmented using K-Means clustering.")

# Scatter Plot
st.subheader("📊 Spend vs Bookings (Clustered)")
fig, ax = plt.subplots()
for c in df["Cluster"].unique():
    cluster_data = df[df["Cluster"] == c]
    ax.scatter(cluster_data["Spend"], cluster_data["Bookings"], label=f"Cluster {c}")
ax.set_xlabel("Spend")
ax.set_ylabel("Bookings")
ax.legend()
st.pyplot(fig)

# Cluster Summary
st.subheader("📋 Cluster Summary")
st.dataframe(df.groupby("Cluster")[["Spend", "Bookings", "RecencyDays"]].mean().round(2))

# Recommendations
st.subheader("📑 Personalized Recommendations")
st.dataframe(df[["CustomerID", "PreferredCategory", "Cluster", "Recommendation"]])