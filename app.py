
import os
import sys
from datetime import date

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


# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="TeamPulse | Organisation Data Hub",
    page_icon="T",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================================
# ENTERPRISE DESIGN SYSTEM
# ==========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

:root {
    --navy: #172b4d;
    --blue: #315efb;
    --text: #26364a;
    --muted: #758195;
    --border: #e6eaf0;
    --background: #f6f8fb;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: var(--background);
    color: var(--text);
}

.block-container {
    max-width: 1500px;
    padding: 2rem 2.5rem;
}

[data-testid="stSidebar"] {
    background: #ffffff;
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 1.5rem;
}

.brand {
    color: var(--navy);
    font-size: 25px;
    font-weight: 700;
    letter-spacing: -1px;
}

.brand-sub {
    color: var(--muted);
    font-size: 10px;
    font-weight: 600;
    letter-spacing: 1.5px;
    margin-top: 3px;
}

.sidebar-label {
    color: #8a95a5;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1.3px;
    margin-top: 25px;
    margin-bottom: 10px;
}

/* FIXED SIDEBAR NAVIGATION */

[data-testid="stSidebar"] [data-testid="stRadio"] {
    gap: 8px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    color: #26364a !important;
    opacity: 1 !important;
    font-size: 13px !important;
    font-weight: 500 !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label p {
    color: #26364a !important;
    opacity: 1 !important;
    font-size: 13px !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label span {
    color: #26364a !important;
    opacity: 1 !important;
}

[data-testid="stSidebar"] [role="radiogroup"] label {
    color: #26364a !important;
}

[data-testid="stSidebar"] [role="radiogroup"] p {
    color: #26364a !important;
    opacity: 1 !important;
}

.page-kicker {
    color: var(--blue);
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.3px;
    margin-bottom: 7px;
}

.page-title {
    color: var(--navy);
    font-size: 29px;
    font-weight: 700;
    letter-spacing: -1px;
    margin-bottom: 5px;
}

.page-subtitle {
    color: var(--muted);
    font-size: 13px;
    margin-bottom: 23px;
}

.section-title {
    color: var(--navy);
    font-size: 16px;
    font-weight: 650;
    margin-bottom: 12px;
}

.section-caption {
    color: var(--muted);
    font-size: 12px;
    margin-top: -8px;
    margin-bottom: 15px;
}

.metric-card {
    background: #ffffff;
    border: 1px solid var(--border);
    border-radius: 9px;
    padding: 17px 19px;
    min-height: 105px;
}

.metric-label {
    color: var(--muted);
    font-size: 11px;
    font-weight: 600;
    margin-bottom: 10px;
}

.metric-value {
    color: var(--navy);
    font-size: 27px;
    font-weight: 700;
    letter-spacing: -0.8px;
}

.metric-note {
    color: #8490a0;
    font-size: 10px;
    margin-top: 5px;
}

.provider-card {
    background: #ffffff;
    border: 1px solid var(--border);
    border-radius: 9px;
    padding: 16px;
    min-height: 125px;
}

.provider-name {
    color: var(--navy);
    font-size: 13px;
    font-weight: 650;
    margin-bottom: 12px;
}

.provider-count {
    color: var(--navy);
    font-size: 24px;
    font-weight: 700;
}

.provider-caption {
    color: var(--muted);
    font-size: 11px;
    margin-top: 3px;
}

.panel {
    background: #ffffff;
    border: 1px solid var(--border);
    border-radius: 9px;
    padding: 18px;
}

.footer {
    color: #929cab;
    font-size: 10px;
    text-align: center;
    padding-top: 15px;
}

div.stButton > button {
    border-radius: 6px;
    font-size: 12px;
    font-weight: 600;
    min-height: 38px;
}

div.stButton > button[kind="primary"] {
    background: var(--blue);
    border-color: var(--blue);
}

[data-testid="stMetric"] {
    background: #ffffff;
    border: 1px solid var(--border);
    border-radius: 9px;
    padding: 15px;
}

[data-testid="stMetricLabel"] {
    color: var(--muted);
    font-size: 11px;
}

[data-testid="stMetricValue"] {
    color: var(--navy);
    font-size: 25px;
    font-weight: 700;
}

[data-testid="stDataFrame"] {
    border: 1px solid var(--border);
    border-radius: 8px;
    overflow: hidden;
}

div[data-baseweb="select"] > div {
    border-radius: 6px;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 22px;
}

.stTabs [data-baseweb="tab"] {
    font-size: 12px;
    font-weight: 600;
}

hr {
    border-color: var(--border);
}

</style>
""", unsafe_allow_html=True)


# ==========================================================
# DATABASE INITIALISATION
# ==========================================================

initialize_database()
seed_database()


# ==========================================================
# DATA ACCESS
# ==========================================================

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

        df = pd.DataFrame(records)

        if not df.empty:
            df["Created At"] = pd.to_datetime(
                df["Created At"],
                errors="coerce"
            )

        return df, raw_count

    finally:
        db.close()


# ==========================================================
# REUSABLE DISPLAY FUNCTIONS
# ==========================================================

def metric_card(label, value, note):

    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-note">{note}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def provider_card(name, count, total):

    percentage = (
        (count / total) * 100
        if total > 0 else 0
    )

    st.markdown(
        f"""
        <div class="provider-card">
            <div class="provider-name">{name}</div>
            <div class="provider-count">{count:,}</div>
            <div class="provider-caption">
                Processed records · {percentage:.1f}% of total
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


# ==========================================================
# SIDEBAR
# ==========================================================

st.sidebar.markdown(
    '<div class="brand">TeamPulse</div>'
    '<div class="brand-sub">ORGANISATION DATA HUB</div>',
    unsafe_allow_html=True
)

st.sidebar.markdown(
    '<div class="sidebar-label">WORKSPACE</div>',
    unsafe_allow_html=True
)

role = st.sidebar.selectbox(
    "Access view",
    ["Admin", "Manager", "Member"]
)

st.sidebar.caption(
    "Demonstration role selection. "
    "Production authentication is not configured."
)

st.sidebar.markdown(
    '<div class="sidebar-label">NAVIGATION</div>',
    unsafe_allow_html=True
)

page = st.sidebar.radio(
    "Select a section",
    [
        "Overview",
        "Data Explorer",
        "About TeamPulse"
    ],
    label_visibility="collapsed"
)

st.sidebar.divider()

st.sidebar.markdown(
    '<div class="sidebar-label">DATA OPERATIONS</div>',
    unsafe_allow_html=True
)

if st.sidebar.button(
    "Collect latest data",
    type="primary",
    use_container_width=True
):

    with st.spinner("Collecting data from connected providers..."):

        try:

            results = collect_all_data()

            st.session_state["last_collection"] = results

            for provider, status in results.items():

                if status == "Success":
                    st.sidebar.success(
                        f"{provider}: Successful"
                    )
                else:
                    st.sidebar.warning(
                        f"{provider}: {status}"
                    )

            st.rerun()

        except Exception as error:

            st.sidebar.error(
                f"Collection failed: {error}"
            )

st.sidebar.divider()

st.sidebar.caption("TeamPulse · Internal data platform")
st.sidebar.caption("Python · Streamlit · SQLAlchemy")


# ==========================================================
# LOAD DATA
# ==========================================================

try:

    df, raw_count = load_data(role)

except Exception as error:

    st.error("Unable to retrieve dashboard data.")

    with st.expander("Technical details"):
        st.exception(error)

    st.stop()


provider_names = [
    "GitHub",
    "Hacker News",
    "Open-Meteo"
]

total_records = len(df)

active_providers = (
    df["Provider"].nunique()
    if not df.empty else 0
)

latest_update = (
    df["Created At"].max()
    if not df.empty else None
)


# ==========================================================
# PAGE HEADER
# ==========================================================

st.markdown(
    '<div class="page-kicker">TEAMPULSE / WORKSPACE</div>',
    unsafe_allow_html=True
)

if page == "Overview":

    st.markdown(
        '<div class="page-title">Organisation Overview</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="page-subtitle">'
        'Monitor data collection, provider activity and organisation information.'
        '</div>',
        unsafe_allow_html=True
    )

elif page == "Data Explorer":

    st.markdown(
        '<div class="page-title">Data Explorer</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="page-subtitle">'
        'Search, filter and export information from connected data sources.'
        '</div>',
        unsafe_allow_html=True
    )

else:

    st.markdown(
        '<div class="page-title">About TeamPulse</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="page-subtitle">'
        'Platform information, architecture and connected services.'
        '</div>',
        unsafe_allow_html=True
    )


# ==========================================================
# OVERVIEW PAGE
# ==========================================================

if page == "Overview":

    st.markdown(
        '<div class="section-title">Operational summary</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card(
            "PROCESSED RECORDS",
            f"{total_records:,}",
            "Available in the selected access view"
        )

    with c2:
        metric_card(
            "RAW RECORDS",
            f"{raw_count:,}",
            "Original provider responses stored"
        )

    with c3:
        metric_card(
            "DATA PROVIDERS",
            f"{active_providers} / 3",
            "Providers represented in current data"
        )

    with c4:
        metric_card(
            "LATEST UPDATE",
            latest_update.strftime("%d %b %Y")
            if pd.notna(latest_update)
            else "N/A",
            "Most recent processed record"
        )

    st.write("")

    # CONNECTED PROVIDERS

    st.markdown(
        '<div class="section-title">Connected data sources</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-caption">'
        'Distribution of records across configured external providers.'
        '</div>',
        unsafe_allow_html=True
    )

    p1, p2, p3 = st.columns(3)

    for column, provider in zip(
        [p1, p2, p3],
        provider_names
    ):

        count = (
            len(df[df["Provider"] == provider])
            if not df.empty else 0
        )

        with column:
            provider_card(
                provider,
                count,
                total_records
            )

    st.write("")

    # CHART AND COLLECTION INFORMATION

    chart_col, activity_col = st.columns(
        [1.7, 1],
        gap="large"
    )

    with chart_col:

        st.markdown(
            '<div class="section-title">Provider distribution</div>',
            unsafe_allow_html=True
        )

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
                template="plotly_white"
            )

            fig.update_traces(
                marker_color="#315efb",
                textposition="outside",
                hovertemplate=(
                    "<b>%{x}</b><br>"
                    "Records: %{y}<extra></extra>"
                )
            )

            fig.update_layout(
                height=330,
                margin=dict(
                    l=10,
                    r=15,
                    t=15,
                    b=10
                ),
                xaxis_title=None,
                yaxis_title="Records",
                showlegend=False,
                font=dict(
                    family="Inter",
                    color="#26364a"
                ),
                plot_bgcolor="#ffffff",
                paper_bgcolor="#ffffff"
            )

            fig.update_yaxes(
                showgrid=True,
                gridcolor="#edf0f4",
                zeroline=False
            )

            fig.update_xaxes(
                showgrid=False
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:

            st.info("No provider data is available yet.")

    with activity_col:

        st.markdown(
            '<div class="section-title">Configured sources</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            """
            <div class="panel">
                <div class="metric-label">DATA PROVIDERS</div>
                <p><b>GitHub</b><br>
                <span style="color:#758195;font-size:11px">
                Repository information</span></p>
                <hr>
                <p><b>Hacker News</b><br>
                <span style="color:#758195;font-size:11px">
                Technology news information</span></p>
                <hr>
                <p><b>Open-Meteo</b><br>
                <span style="color:#758195;font-size:11px">
                Weather information</span></p>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.write("")

        st.markdown(
            '<div class="section-title">Latest collection result</div>',
            unsafe_allow_html=True
        )

        if "last_collection" in st.session_state:

            for provider, status in (
                st.session_state["last_collection"].items()
            ):

                st.write(f"**{provider}** — {status}")

        else:

            st.caption(
                "No collection result is available in this session yet."
            )

    st.divider()

    # RECENT RECORDS

    st.markdown(
        '<div class="section-title">Recently processed records</div>',
        unsafe_allow_html=True
    )

    if not df.empty:

        recent = (
            df.sort_values(
                "Created At",
                ascending=False
            )
            .head(8)
        )

        st.dataframe(
            recent,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "No processed records are currently available."
        )


# ==========================================================
# DATA EXPLORER PAGE
# ==========================================================

elif page == "Data Explorer":

    st.markdown(
        '<div class="section-title">Record management</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-caption">'
        'Use the filters below to narrow down the collected dataset.'
        '</div>',
        unsafe_allow_html=True
    )

    if not df.empty:

        filter1, filter2, filter3 = st.columns(
            [1, 1, 2]
        )

        with filter1:

            selected_provider = st.selectbox(
                "Provider",
                ["All providers"] + sorted(
                    df["Provider"].dropna().unique().tolist()
                )
            )

        with filter2:

            selected_type = st.selectbox(
                "Record type",
                ["All types"] + sorted(
                    df["Type"].dropna().astype(str).unique().tolist()
                )
            )

        with filter3:

            search_text = st.text_input(
                "Search records",
                placeholder="Search by title, keyword or value..."
            )

        filtered_df = df.copy()

        if selected_provider != "All providers":

            filtered_df = filtered_df[
                filtered_df["Provider"] == selected_provider
            ]

        if selected_type != "All types":

            filtered_df = filtered_df[
                filtered_df["Type"].astype(str) == selected_type
            ]

        if search_text.strip():

            mask = (
                filtered_df.astype(str)
                .apply(
                    lambda col: col.str.contains(
                        search_text,
                        case=False,
                        na=False
                    )
                )
                .any(axis=1)
            )

            filtered_df = filtered_df[mask]

        valid_dates = filtered_df["Created At"].dropna()

        if not valid_dates.empty:

            min_date = valid_dates.min().date()
            max_date = valid_dates.max().date()

            date_col1, date_col2 = st.columns(2)

            with date_col1:

                start_date = st.date_input(
                    "From date",
                    value=min_date,
                    min_value=min_date,
                    max_value=max_date
                )

            with date_col2:

                end_date = st.date_input(
                    "To date",
                    value=max_date,
                    min_value=min_date,
                    max_value=max_date
                )

            if start_date > end_date:

                st.warning(
                    "The start date must be before the end date."
                )

                filtered_df = filtered_df.iloc[0:0]

            else:

                date_mask = (
                    filtered_df["Created At"].dt.date.between(
                        start_date,
                        end_date
                    )
                )

                filtered_df = filtered_df[date_mask]

        st.divider()

        result_col, export_col = st.columns(
            [2, 1]
        )

        with result_col:

            st.markdown(
                f"**{len(filtered_df):,} records found**"
            )

        with export_col:

            st.download_button(
                "Export CSV",
                data=filtered_df.to_csv(
                    index=False
                ).encode("utf-8"),
                file_name="teampulse_records.csv",
                mime="text/csv",
                use_container_width=True
            )

        st.dataframe(
            filtered_df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "No records are available for the selected role."
        )


# ==========================================================
# ABOUT TEAMPULSE PAGE
# ==========================================================

else:

    st.markdown(
        '<div class="section-title">Platform overview</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    TeamPulse is an organisation data hub designed to collect,
    process and present information from multiple external data providers.

    The application maintains a separation between original provider
    responses and processed records. It also provides role-scoped
    data views through its access-control layer.
    """)

    st.divider()

    left, right = st.columns(2)

    with left:

        st.markdown("#### Platform components")

        st.write("- Python and Streamlit")
        st.write("- SQLAlchemy relational database")
        st.write("- Pandas data processing")
        st.write("- Plotly data visualisation")
        st.write("- Azure App Service deployment")

    with right:

        st.markdown("#### Connected providers")

        st.write("- GitHub API")
        st.write("- Hacker News Firebase API")
        st.write("- Open-Meteo API")

    st.divider()

    st.markdown("#### Data management")

    st.write(
        "Raw provider responses are stored separately from processed "
        "records. Organisation and team identifiers are used by the "
        "application's role-scoped query layer."
    )

    st.markdown("#### Demonstration access")

    st.write(
        "The application includes Admin, Manager and Member "
        "demonstration views. These views illustrate data scoping "
        "and should not be interpreted as production authentication."
    )


# ==========================================================
# FOOTER
# ==========================================================

st.divider()

st.markdown(
    '<div class="footer">'
    'TEAMPULSE · ORGANISATION DATA HUB'
    '</div>',
    unsafe_allow_html=True
)
