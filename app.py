import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.title("Wine Quality: Normal Distribution and Z-Scores")
st.write("**Problem statement:** A quality-control team measures several properties of product batches. It wants to understand the distribution of each measurement and flag unusually distant values for review.")
st.write("**Team 12:** Namratha CR, Manya S, Sandesh, Sayed Sahil")

# Load data
df = pd.read_csv("winequality-red.csv", sep=";")
cols = ["pH", "density", "alcohol", "residual sugar"]
st.write("Total records:", len(df))

# Choose a measurement
col = st.selectbox("Choose a measurement", cols)
data = df[col]
mean = data.mean()
std = data.std()

st.subheader("Statistics")
a, b, c = st.columns(3)
a.metric("Mean", round(mean, 4))
b.metric("Standard deviation", round(std, 4))
c.metric("Skewness", round(data.skew(), 2))

# Histogram with normal curve
st.subheader("Histogram and normal curve")
fig, ax = plt.subplots()
ax.hist(data, bins=40, density=True, edgecolor="white")
x = np.linspace(data.min(), data.max(), 300)
y = np.exp(-0.5 * ((x - mean) / std) ** 2) / (std * np.sqrt(2 * np.pi))
ax.plot(x, y, color="red")
ax.set_xlabel(col)
ax.set_ylabel("Density")
st.pyplot(fig)

# Z-scores and flagged records
z = (data - mean) / std
flagged = df.loc[z.abs() > 3, cols].copy()
flagged["z-score"] = z[z.abs() > 3].round(2)

st.subheader("Flagged records (|z| > 3)")
st.write("Number flagged:", len(flagged))
st.dataframe(flagged)

# Observed vs expected
st.subheader("Observed vs expected (68-95-99.7 rule)")
table = pd.DataFrame({
    "Range": ["within 1 SD", "within 2 SD", "within 3 SD"],
    "Expected %": [68.27, 95.45, 99.73],
    "Observed %": [round((z.abs() <= k).mean() * 100, 2) for k in (1, 2, 3)],
})
st.table(table)

st.info("A flagged value is only unusual, not necessarily wrong. "
        "Check it before removing it.")
