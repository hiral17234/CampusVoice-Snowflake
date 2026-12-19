
import streamlit as st
import pandas as pd

# =====================================================
# 1. SNOWFLAKE CONNECTION
# =====================================================

st.set_page_config(
    page_title="CampusVoice Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("📊 CampusVoice")
st.subheader("Smart Campus Issue Analytics")
st.caption("Powered by Snowflake Cloud Data Warehouse")

try:
    conn = st.connection("snowflake")
    session = conn.session()

    # Fetch actual records from Snowflake
    df = session.sql("""
        SELECT
            REPORT_ID,
            DESCRIPTION,
            CATEGORY,
            LOCATION,
            STATUS,
            UPVOTES,
            CREATED_AT
        FROM CAMPUSVOICE_DB.CAMPUS_ISSUES.CAMPUS_REPORTS
        ORDER BY CREATED_AT DESC
    """).to_pandas()

except Exception as e:
    st.error("Unable to connect to Snowflake.")
    st.exception(e)
    st.stop()


# =====================================================
# 2. DATA PREPARATION
# =====================================================

if df.empty:
    st.warning("No reports available in Snowflake.")
    st.stop()

# Normalize status values
df["STATUS"] = (
    df["STATUS"]
    .fillna("UNKNOWN")
    .astype(str)
    .str.strip()
    .str.upper()
)

# Handle missing numerical values
df["UPVOTES"] = pd.to_numeric(
    df["UPVOTES"],
    errors="coerce"
).fillna(0)

# =====================================================
# 3. SUMMARY STATISTICS
# =====================================================

total = len(df)

status_counts = df["STATUS"].value_counts()

pending = int(status_counts.get("PENDING", 0))
under_review = int(status_counts.get("UNDER REVIEW", 0))
in_progress = int(status_counts.get("IN PROGRESS", 0))
resolved = int(status_counts.get("RESOLVED", 0))
rejected = int(status_counts.get("REJECTED", 0))
reported = int(status_counts.get("REPORTED", 0))

votes = int(df["UPVOTES"].sum())

st.divider()
st.subheader("📌 Campus Issue Overview")

a, b, c, d = st.columns(4)

a.metric("Total Reports", total)
b.metric("Pending", pending)
c.metric("Under Review", under_review)
d.metric("Resolved", resolved)

e, f, g = st.columns(3)

e.metric("In Progress", in_progress)
f.metric("Rejected", rejected)
g.metric("Total Upvotes", votes)

st.caption(
    "Statistics are calculated from records retrieved "
    "directly from the Snowflake database."
)

st.divider()


# =====================================================
# 4. CATEGORY-WISE ANALYTICS
# =====================================================

st.subheader("📊 Reports by Category")

category = (
    df.groupby("CATEGORY")
    .size()
    .reset_index(name="REPORTS")
    .sort_values("REPORTS", ascending=False)
)

st.bar_chart(
    category,
    x="CATEGORY",
    y="REPORTS"
)

st.dataframe(
    category,
    use_container_width=True,
    hide_index=True
)

st.divider()


# =====================================================
# 5. CAMPUS LOCATION HOTSPOTS
# =====================================================

st.subheader("📍 Campus Issue Hotspots")

location = (
    df.groupby("LOCATION")
    .size()
    .reset_index(name="TOTAL_ISSUES")
    .sort_values("TOTAL_ISSUES", ascending=False)
)

st.bar_chart(
    location,
    x="LOCATION",
    y="TOTAL_ISSUES"
)

st.dataframe(
    location,
    use_container_width=True,
    hide_index=True
)

st.divider()


# =====================================================
# 6. STATUS-WISE ANALYSIS
# =====================================================

st.subheader("📈 Issue Resolution Analysis")

status = (
    df.groupby("STATUS")
    .size()
    .reset_index(name="TOTAL_REPORTS")
    .sort_values("TOTAL_REPORTS", ascending=False)
)

st.bar_chart(
    status,
    x="STATUS",
    y="TOTAL_REPORTS"
)

st.dataframe(
    status,
    use_container_width=True,
    hide_index=True
)

st.divider()


# =====================================================
# 7. RESOLUTION RATE
# =====================================================

st.subheader("✅ Issue Resolution Rate")

resolution_rate = (resolved / total) * 100 if total else 0

col1, col2 = st.columns(2)

col1.metric(
    "Resolution Rate",
    f"{resolution_rate:.2f}%"
)

col2.metric(
    "Unresolved Reports",
    total - resolved - rejected
)

st.progress(min(resolution_rate / 100, 1.0))

st.caption(
    "Resolution rate = Resolved reports / Total reports × 100."
)


# =====================================================
# 8. SMART CAMPUS PRIORITY RANKING
# =====================================================

st.divider()
st.subheader("🚨 Smart Campus Priority Ranking")

# Assign priority points to unresolved statuses
priority_df = df.copy()

resolved_statuses = ["RESOLVED", "CLOSED", "REJECTED"]

priority_df["OPEN_ISSUE_SCORE"] = (
    ~priority_df["STATUS"].isin(resolved_statuses)
).astype(int) * 5

priority = (
    priority_df.groupby("LOCATION")
    .agg(
        TOTAL_ISSUES=("REPORT_ID", "count"),
        OPEN_ISSUES=("OPEN_ISSUE_SCORE", "sum"),
        TOTAL_UPVOTES=("UPVOTES", "sum")
    )
    .reset_index()
)

priority["PRIORITY_SCORE"] = (
    priority["OPEN_ISSUES"] * 5
    + priority["TOTAL_UPVOTES"]
)

priority = priority.sort_values(
    "PRIORITY_SCORE",
    ascending=False
)

st.caption(
    "Priority score = 5 × unresolved reports + total upvotes. "
    "Higher scores indicate locations requiring more attention."
)

st.dataframe(
    priority,
    use_container_width=True,
    hide_index=True
)

st.subheader("🏆 Highest Priority Campus Location")

if not priority.empty:

    top_issue = priority.iloc[0]

    st.metric(
        "Recommended Priority",
        str(top_issue["LOCATION"]),
        f"{int(top_issue['PRIORITY_SCORE'])} points"
    )

    st.write(
        f"**Category-independent location ranking:** "
        f"{top_issue['LOCATION']}"
    )


# =====================================================
# 9. CATEGORY AND LOCATION MAINTENANCE PRIORITY
# =====================================================

st.divider()
st.subheader("🚨 Campus Maintenance Priority")

maintenance_df = session.sql("""
    SELECT
        CATEGORY,
        LOCATION,

        COUNT(*) AS TOTAL_REPORTS,

        COUNT_IF(
            COALESCE(UPPER(TRIM(STATUS)), 'UNKNOWN')
            NOT IN ('RESOLVED', 'CLOSED', 'REJECTED')
        ) AS OPEN_REPORTS,

        SUM(COALESCE(UPVOTES, 0)) AS TOTAL_UPVOTES

    FROM CAMPUSVOICE_DB.CAMPUS_ISSUES.CAMPUS_REPORTS

    GROUP BY CATEGORY, LOCATION
""").to_pandas()

if not maintenance_df.empty:

    maintenance_df["PRIORITY_SCORE"] = (
        maintenance_df["OPEN_REPORTS"] * 5
        + maintenance_df["TOTAL_UPVOTES"]
    )

    maintenance_df = maintenance_df.sort_values(
        "PRIORITY_SCORE",
        ascending=False
    )

    st.caption(
        "Priority score = 5 × unresolved reports + total upvotes. "
        "This is a prototype scoring rule, not a validated risk model."
    )

    st.dataframe(
        maintenance_df,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("🏆 Highest Priority Category and Location")

    top_maintenance = maintenance_df.iloc[0]

    st.metric(
        "Priority Location",
        str(top_maintenance["LOCATION"]),
        f"{top_maintenance['CATEGORY']} | "
        f"Score: {int(top_maintenance['PRIORITY_SCORE'])}"
    )

else:
    st.info("No maintenance records available.")


# =====================================================
# 10. COMPLETE CAMPUS REPORTS
# =====================================================

st.divider()
st.subheader("📋 All Campus Reports")

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)


# =====================================================
# 11. DATA SOURCE INFORMATION
# =====================================================

st.divider()

st.subheader("☁️ Snowflake Data Source")

st.success(
    "Successfully retrieved CampusVoice analytics from Snowflake!"
)

st.write("**Database:** CAMPUSVOICE_DB")
st.write("**Schema:** CAMPUS_ISSUES")
st.write("**Table:** CAMPUS_REPORTS")
st.write("**Warehouse:** COMPUTE_WH")

st.caption(
    "CampusVoice Analytics | Snowflake-powered analytical dashboard"
)
