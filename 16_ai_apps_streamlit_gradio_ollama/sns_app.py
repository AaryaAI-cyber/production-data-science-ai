
import streamlit as st, seaborn as sns, matplotlib.pyplot as plt, pandas as pd
sns.set_theme(style="whitegrid")
tips = pd.read_csv("data/tips_dataset.csv")
st.title("Seaborn Bootcamp — Tips Data Visualization App")
st.write("A simple app to explore the tips dataset with Seaborn.")

def display_plot(title, plot_func):          # helper: makes a figure, lets the chart draw on it, shows it in Streamlit
    st.subheader(title)
    fig, ax = plt.subplots(figsize=(8, 5))
    plot_func(ax)
    st.pyplot(fig)
    plt.close(fig)                           # free memory

charts = {
 "Scatter Plot":   lambda ax: sns.scatterplot(data=tips, x="total_bill", y="tip", hue="time", size="size", ax=ax),
 "Line Plot":      lambda ax: sns.lineplot(data=tips, x="size", y="total_bill", hue="sex", marker="o", ax=ax),
 "Bar Plot":       lambda ax: sns.barplot(data=tips, x="day", y="total_bill", hue="sex", ax=ax),
 "Box Plot":       lambda ax: sns.boxplot(data=tips, x="day", y="tip", hue="smoker", ax=ax),
 "Violin Plot":    lambda ax: sns.violinplot(data=tips, x="day", y="total_bill", hue="time", split=True, ax=ax),
 "Count Plot":     lambda ax: sns.countplot(data=tips, x="day", hue="smoker", ax=ax),
 "Regression Plot":lambda ax: sns.regplot(data=tips, x="total_bill", y="tip", line_kws={"color": "red"}, ax=ax),
 "Histogram":      lambda ax: sns.histplot(data=tips, x="total_bill", bins=20, kde=True, ax=ax),
 "Strip Plot":     lambda ax: sns.stripplot(data=tips, x="day", y="tip", hue="sex", jitter=True, ax=ax),
 "KDE Plot":       lambda ax: sns.kdeplot(data=tips, x="total_bill", hue="sex", fill=True, ax=ax),
}
choice = st.sidebar.multiselect("Choose charts", list(charts), default=list(charts)[:3])
for name in choice:
    display_plot(name, charts[name])
