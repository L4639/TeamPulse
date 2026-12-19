
import streamlit as st
import pandas as pd
import plotly.express as px

from database import (
    initialize_database,
    seed_database,
    SessionLocal,
    Organisation,
    Team,
    User,
    RawData,
    ProcessedData
)

from services.data_collector import collect_all_data
from services.access_control import get_scoped_query


# Page configuration
st.set_page_config(
    page_title="TeamPulse",
    page_icon="📊",
    layout="wide"
)

# Prepare database
initialize_database()
seed_database()


# Load database records

def load_data(role):
    db = SessionLocal()

    try:
        # Get processed records allowed for this role
        query = get_scoped_query(
            db, ProcessedData, role
        )

        records = query.order_by(
            ProcessedData.created_at.desc()
        ).all()

        # Get raw records allowed for this role
        raw_query = get_scoped_query(
            db, RawData, role
        )

        raw_count = raw_query.count()

        data = [
            {
                "Provider": r.provider,
                "Title": r.title,
                "Value": r.value,
                "Team ID": r.team_id,
                "Date": r.created_at
            }
            for r in records
        ]

        return pd.DataFrame(data), raw_count

    finally:
        db.close()


# Sidebar
st.sidebar.title("TeamPulse")
st.sidebar.caption("Organisation Data Hub")

role = st.sidebar.selectbox(
    "Select demo role",
    ["Admin", "Manager", "Member"]
)

st.sidebar.info(
    "Demo role selection only. "
    "Production sign-in will use Microsoft Entra ID."
)

if st.sidebar.button("Collect Latest Data"):
    with st.spinner("Collecting information from APIs..."):
        try:
            result = collect_all_data()

            for provider, status in result.items():
                st.sidebar.write(f"{provider}: {status}")

            st.rerun()

        except Exception as error:
            st.sidebar.error(str(error))


# Main dashboard
st.title("📊 TeamPulse Dashboard")
st.write("Your organisation's data in one place.")

data, raw_count = load_data(role)


if data.empty:
    st.warning(
        "No processed data available. "
        "Click 'Collect Latest Data' to fetch information."
    )

else:

    # Summary cards
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Processed Records",
        len(data)
    )

    col2.metric(
        "Raw Records",
        raw_count
    )

    col3.metric(
        "Data Providers",
        data["Provider"].nunique()
    )

    st.divider()

    # Provider chart
    st.subheader("Data by Provider")

    provider_counts = (
        data["Provider"]
        .value_counts()
        .reset_index()
    )

    provider_counts.columns = ["Provider", "Records"]

    fig = px.bar(
        provider_counts,
        x="Provider",
        y="Records",
        title="Records collected from each provider"
    )

    st.plotly_chart(fig, use_container_width=True)

    # Provider filter
    st.subheader("Collected Information")

    selected_provider = st.selectbox(
        "Filter by provider",
        ["All"] + sorted(data["Provider"].unique().tolist())
    )

    if selected_provider != "All":
        filtered_data = data[
            data["Provider"] == selected_provider
        ]
    else:
        filtered_data = data

    st.dataframe(
        filtered_data,
        use_container_width=True,
        hide_index=True
    )

    # Raw data information
    st.divider()

    st.subheader("Data Collection Summary")

    st.write(
        f"Currently displaying {len(data)} processed records "
        f"and {raw_count} original API responses."
    )

    st.success("TeamPulse dashboard is running!")

st.caption(
    "TeamPulse | Demo Organisation Data Hub"
)
