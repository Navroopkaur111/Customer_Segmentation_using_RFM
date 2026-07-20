import streamlit as st
import pandas as pd
import plotly.express as px


st.set_page_config(
    page_title="We Connect Dashboard",
    page_icon="📊",
    layout="wide"
)

df = pd.read_csv("Customer_Segmentation_Output.csv")


st.sidebar.title("📊 WE CONNECT")

page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "Customers",
        "Dataset",
        "RFM Analysis",
        "Segments",
        "Top Customers",
        "Reports",
        "Survey"
    ]
)

if page == "Overview":

    st.title("📊 Customer Segmentation Dashboard")

    total_customers = len(df)
    total_revenue = df["Monetary"].sum()

    loyal = len(df[df["Segment"] == "Loyal Customer"])
    high_value = len(df[df["Segment"] == "High Value Customer"])
    new = len(df[df["Segment"] == "New Customer"])
    inactive = len(df[df["Segment"] == "Inactive Customer"])

    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric("Customers", total_customers)
    c2.metric("Revenue", f"₹{total_revenue:,.0f}")
    c3.metric("Loyal", loyal)
    c4.metric("High Value", high_value)
    c5.metric("Inactive", inactive)

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Customer Segment Distribution")

        segment_counts = (
            df["Segment"]
            .value_counts()
            .reset_index()
        )

        segment_counts.columns = [
            "Segment",
            "Count"
        ]

        fig = px.pie(
            segment_counts,
            names="Segment",
            values="Count",
            hole=0.4
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        st.subheader("Revenue By Segment")

        revenue = (
            df.groupby("Segment")["Monetary"]
            .sum()
            .reset_index()
        )

        fig = px.bar(
            revenue,
            x="Segment",
            y="Monetary",
            color="Segment"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

elif page == "Customers":

    st.title("👥 Customers")

    search = st.text_input(
        "Search Customer"
    )

    filtered_df = df

    if search:

        filtered_df = df[
            df["CustomerName"]
            .astype(str)
            .str.contains(
                search,
                case=False,
                na=False
            )
        ]

    st.dataframe(
        filtered_df,
        use_container_width=True
    )

elif page == "Dataset":

    st.title("📊 Dataset")

    st.write(
        "Raw Customer Segmentation Dataset"
    )

    st.dataframe(
        df,
        use_container_width=True
    )


elif page == "RFM Analysis":

    st.title("📈 RFM Analysis")

    col1, col2, col3 = st.columns(3)

    with col1:

        fig = px.histogram(
            df,
            x="Recency",
            title="Recency Distribution"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        fig = px.histogram(
            df,
            x="Frequency",
            title="Frequency Distribution"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col3:

        fig = px.histogram(
            df,
            x="Monetary",
            title="Monetary Distribution"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.subheader(
        "RFM Score Distribution"
    )

    fig = px.histogram(
        df,
        x="RFM_Total",
        nbins=10
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


elif page == "Segments":

    st.title("🎯 Customer Segments")

    tabs = st.tabs([
        "Loyal",
        "High Value",
        "New",
        "Inactive"
    ])
    with tabs[0]:
        st.dataframe(
            df[df["Segment"] == "Loyal Customer"]
        )

    with tabs[1]:
        st.dataframe(
            df[df["Segment"] == "High Value Customer"]
        )

    with tabs[2]:
        st.dataframe(
            df[df["Segment"] == "New Customer"]
        )

    with tabs[3]:
        st.dataframe(
            df[df["Segment"] == "Inactive Customer"]
        )
elif page == "Top Customers":

    st.title("🏆 Top Customers")

    top10 = (
        df.sort_values(
            by="Monetary",
            ascending=False
        )
        .head(10)
    )

    fig = px.bar(
        top10,
        x="CustomerName",
        y="Monetary",
        color="Monetary",
        title="Top 10 Customers"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.dataframe(
        top10,
        use_container_width=True
    )

elif page == "Reports":

    st.title("📄 Reports")

    summary = (
        df.groupby("Segment")
        .agg({
            "Monetary":"sum",
            "Recency":"mean",
            "Frequency":"mean"
        })
        .reset_index()
    )

    st.dataframe(
        summary,
        use_container_width=True
    )

    csv = df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        "📥 Download Report",
        data=csv,
        file_name="RFM_Report.csv",
        mime="text/csv"
    )

elif page == "Survey":

    st.title("📝 Customer Feedback Survey")

    name = st.text_input(
        "Customer Name"
    )

    rating = st.slider(
        "Rate our service",
        1,
        5,
        3
    )

    feedback = st.text_area(
        "Feedback"
    )

    if st.button("Submit Survey"):

        st.success(
            f"Thank you {name}! Your feedback has been recorded."
        )
st.markdown("---")

st.markdown(
"""
### We Connect – Customer Segmentation Using RFM Analysis

**Prepared By:** Navroop Kaur

**Last Updated:** 23 June 2026 | 06:30 PM
"""
)