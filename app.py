
import os
import sys

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, PROJECT_DIR)

import streamlit as st
import pandas as pd
import plotly.express as px

from database import (
    SessionLocal,
    RawData,
    ProcessedData,
    initialize_database,
    seed_database
)

from data_collector import collect_all_data
from services.access_control import get_scoped_query


st.set_page_config(
    page_title="TeamPulse",
    page_icon="📊",
    layout="wide"
)

initialize_database()
seed_database()


def load_data(role):
    db = SessionLocal()

    try:
        processed = get_scoped_query(
            db, ProcessedData, role
        ).all()

        raw_count = get_scoped_query(
            db, RawData, role
        ).count()

        records = []

        for item in processed:
            records.append({
                "Provider": item.provider,
                "Type": item.record_type,
                "Title": item.title,
                "Value": item.value,
                "Created At": item.created_at
            })

        return pd.DataFrame(records), raw_count

    finally:
        db.close()


st.sidebar.title("📊 TeamPulse")
st.sidebar.caption("Organisation Data Hub")

role = st.sidebar.selectbox(
    "Demo user role",
    ["Admin", "Manager", "Member"]
)

st.sidebar.caption(
    "Demonstration role selection; not production authentication."
)

if st.sidebar.button("Collect Latest Data"):

    with st.spinner("Collecting information..."):
        try:
            results = collect_all_data()

            for provider, status in results.items():
                st.sidebar.write(f"{provider}: {status}")

            st.sidebar.success("Collection completed.")

        except Exception as error:
            st.sidebar.error(str(error))

    st.rerun()


st.title("📊 TeamPulse")
st.subheader("Organisation Data Hub")

st.write(
    "A central dashboard bringing together information "
    "from GitHub, Hacker News and Open-Meteo."
)

st.divider()

try:
    df, raw_count = load_data(role)

    col1, col2, col3 = st.columns(3)

    col1.metric("Processed Records", len(df))
    col2.metric("Raw Records", raw_count)

    provider_count = (
        df["Provider"].nunique() if not df.empty else 0
    )

    col3.metric("Data Providers", provider_count)

    st.divider()

    st.subheader("Data Provider Overview")

    if not df.empty:
        chart_data = (
            df["Provider"]
            .value_counts()
            .rename_axis("Provider")
            .reset_index(name="Records")
        )

        fig = px.bar(
            chart_data,
            x="Provider",
            y="Records",
            text="Records",
            title="Records collected from each provider"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.subheader("Collected Information")

        selected = st.selectbox(
            "Filter provider",
            ["All"] + sorted(df["Provider"].unique().tolist())
        )

        if selected != "All":
            df = df[df["Provider"] == selected]

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info(
            "No records yet. Click Collect Latest Data "
            "to retrieve information."
        )

except Exception as error:
    st.error("Dashboard could not load.")
    st.exception(error)


st.divider()
st.caption("TeamPulse | Built with Python, Streamlit and Azure")
