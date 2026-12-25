import pandas as pd
import streamlit as st

st.title("RoadGuard: near-miss events")
file = st.file_uploader("Upload events.csv", type="csv")
if file:
    df = pd.read_csv(file)
    if df.empty:
        st.info("No High or Critical events were recorded.")
    else:
        levels = st.multiselect("Risk level", ["High", "Critical"], ["High", "Critical"])
        view = df[df["risk"].isin(levels)]
        st.metric("Events", len(view))
        st.bar_chart(view["risk"].value_counts())
        st.dataframe(view)
