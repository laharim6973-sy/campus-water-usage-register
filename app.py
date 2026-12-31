
import streamlit as st
import pandas as pd
import os

from storage import save_reading

st.set_page_config(
    page_title="Campus Water Usage Register",
    page_icon="💧",
    layout="wide"
)

st.title("💧 Campus Water Usage Register")
st.write("Monitor campus water meter readings and identify unusually high usage.")

# Add new meter reading
st.subheader("Add New Meter Reading")

with st.form("reading_form"):

    meter_id = st.selectbox(
        "Select Meter",
        ["M101", "M102", "M103"]
    )

    new_reading = st.number_input(
        "Enter Current Meter Reading (litres)",
        min_value=0.0,
        step=1.0
    )

    submitted = st.form_submit_button("Save Reading")

    if submitted:

        file_path = "data/water_readings.csv"

        if os.path.exists(file_path):

            existing = pd.read_csv(file_path)

            meter_records = existing[
                existing["Meter ID"] == meter_id
            ]

            if not meter_records.empty:

                last_reading = meter_records["Reading"].iloc[-1]

                if new_reading < last_reading:
                    st.error(
                        "Reading cannot be less than the previous reading."
                    )
                else:
                    save_reading(meter_id, new_reading)
                    st.success("Meter reading saved successfully!")

            else:
                save_reading(meter_id, new_reading)
                st.success("First meter reading saved!")

        else:
            save_reading(meter_id, new_reading)
            st.success("First meter reading saved!")


# Display dashboard
file_path = "data/water_readings.csv"

if os.path.exists(file_path):

    df = pd.read_csv(file_path)

    if not df.empty:

        df["Date and Time"] = pd.to_datetime(
            df["Date and Time"],
            format="%d-%m-%Y %H:%M:%S"
        )

        df = df.sort_values("Date and Time")

        # Calculate water used between successive readings
        df["Water Used"] = (
            df.groupby("Meter ID")["Reading"].diff()
        )

        # Map meter IDs to building names
        building_names = {
            "M101": "Academic Block",
            "M102": "Central Library",
            "M103": "Boys Hostel"
        }

        df["Building"] = df["Meter ID"].map(building_names)

        # Different usage limits for each meter
        usage_limits = {
            "M101": 300,
            "M102": 200,
            "M103": 500
        }

        df["Usage Limit"] = df["Meter ID"].map(usage_limits)

        # Check whether usage exceeds the limit
        df["Status"] = df.apply(
            lambda row: "High Usage"
            if pd.notna(row["Water Used"])
            and row["Water Used"] > row["Usage Limit"]
            else "Normal Usage",
            axis=1
        )

        # Building filter
        st.subheader("Filter Records")

        selected_building = st.selectbox(
            "Select Building",
            [
                "All Buildings",
                "Academic Block",
                "Central Library",
                "Boys Hostel"
            ]
        )

        if selected_building == "All Buildings":
            display_df = df.copy()
        else:
            display_df = df[
                df["Building"] == selected_building
            ].copy()

        # Date filter
        date_filter = st.radio(
            "Date Filter",
            ["All Dates", "Select a Date"],
            horizontal=True
        )

        if date_filter == "Select a Date":

            selected_date = st.date_input(
                "Choose a date",
                value=df["Date and Time"].max().date(),
                min_value=df["Date and Time"].min().date(),
                max_value=df["Date and Time"].max().date()
            )

            display_df = display_df[
                display_df["Date and Time"].dt.date == selected_date
            ]

        # Usage summary
        st.subheader("Usage Summary")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Meters",
            display_df["Meter ID"].nunique()
        )

        col2.metric(
            "Total Readings",
            len(display_df)
        )

        col3.metric(
            "High Usage Records",
            (display_df["Status"] == "High Usage").sum()
        )

        # Reading history
        st.subheader("Meter Reading History")

        st.dataframe(display_df, use_container_width=True)

        # Reading trend chart
        st.subheader("Water Reading Trend")

        chart_data = display_df.pivot_table(
            index="Date and Time",
            columns="Building",
            values="Reading"
        )

        st.line_chart(chart_data)

        # High usage alerts
        st.subheader("High Usage Alerts")

        high_usage = display_df[
            display_df["Status"] == "High Usage"
        ]

        if not high_usage.empty:
            st.warning("Unusually high water usage detected!")
            st.dataframe(high_usage, use_container_width=True)
        else:
            st.success("No high usage records found.")

    else:
        st.info("No meter readings available yet.")

else:
    st.info("No records found. Add a meter reading to get started.")
