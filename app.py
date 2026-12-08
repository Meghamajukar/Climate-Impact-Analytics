import streamlit as st
import pandas as pd

from machine_learning.evaluate import evaluate_model

from machine_learning.predict import (
    predict_temperature,
    get_latest_weather
)

from analytics.eda import (
    get_weather_analysis_data,
    get_air_quality_analysis_data,
    get_co2_analysis_data
)

from visualizations.charts import (
    plot_temperature_trend,
    plot_humidity_trend,
    plot_air_quality_trend,
    plot_co2_emissions_trend
)


# Page Configuration
st.set_page_config(
    page_title="Climate Impact Analytics",
    page_icon="🌍",
    layout="wide"
)


# Custom Dashboard Styling
st.markdown("""
<style>

.stMetric {
    background-color: #F0F5F4;
    border: 1px solid #D5E5E0;
    padding: 20px;
    border-radius: 12px;
    box-shadow: 0px 2px 5px rgba(0,0,0,0.05);
}

.stMetric label {
    color: #456B62;
    font-size: 15px;
    font-weight: 600;
}

.stMetric [data-testid="stMetricValue"] {
    color: #164B43;
    font-size: 28px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)


# Sidebar Navigation
st.sidebar.title("🌍 Climate Analytics")

st.sidebar.markdown("Environmental Monitoring Dashboard")

st.sidebar.divider()


# City Selector
st.sidebar.subheader("📍 Select City")

selected_city = st.sidebar.selectbox(
    "Choose a city",
    ["Pune", "Mumbai", "Delhi", "Bengaluru"]
)


st.sidebar.divider()


# Page Navigation
page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Overview",
        "🌤️ Weather Analysis",
        "🌫️ Air Quality",
        "🌍 CO2 Emissions",
        "🤖 AI Temperature Prediction",
        "📈 Model Performance"
    ]
)


st.sidebar.divider()


# Refresh Dashboard
if st.sidebar.button("🔄 Refresh Dashboard", use_container_width=True):
    st.rerun()


# Fetch Selected City Data
weather_df = get_weather_analysis_data(selected_city)

air_df = get_air_quality_analysis_data(selected_city)

co2_df = get_co2_analysis_data()


# Latest Records
latest_weather = weather_df.sort_values(
    "time"
).iloc[-1]

latest_air = air_df.sort_values(
    "time"
).iloc[-1]

latest_co2 = co2_df.sort_values(
    "year"
).iloc[-1]


# Dashboard Header
st.title("🌍 Climate Impact & Environmental Analytics")

st.caption(
    f"Environmental Monitoring Dashboard | Selected City: {selected_city}"
)

st.caption(
    f"🕒 Latest Weather Update: {latest_weather['time']} | "
    f"Latest Air Quality Update: {latest_air['time']}"
)

st.divider()


# Overview Page
if page == "🏠 Overview":

    st.subheader(f"📊 Environmental Overview - {selected_city}")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Temperature",
        f"{latest_weather['temperature']} °C"
    )

    col2.metric(
        "Humidity",
        f"{latest_weather['humidity']} %"
    )

    col3.metric(
        "Wind Speed",
        f"{latest_weather['wind_speed']} km/h"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "PM2.5",
        f"{latest_air['pm2_5']} µg/m³"
    )

    col2.metric(
        "PM10",
        f"{latest_air['pm10']} µg/m³"
    )

    col3.metric(
        "European AQI",
        f"{latest_air['european_aqi']}"
    )

    st.divider()

    st.subheader("🌤️ Weather Analysis")

    col1, col2 = st.columns(2)

    with col1:
        st.plotly_chart(
            plot_temperature_trend(selected_city),
            use_container_width=True
        )

    with col2:
        st.plotly_chart(
            plot_humidity_trend(selected_city),
            use_container_width=True
        )

    st.subheader("🌫️ Air Pollution Analysis")

    st.plotly_chart(
        plot_air_quality_trend(selected_city),
        use_container_width=True
    )


# Weather Analysis Page
elif page == "🌤️ Weather Analysis":

    st.subheader(f"🌤️ Weather Analysis - {selected_city}")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Temperature",
        f"{latest_weather['temperature']} °C"
    )

    col2.metric(
        "Humidity",
        f"{latest_weather['humidity']} %"
    )

    col3.metric(
        "Wind Speed",
        f"{latest_weather['wind_speed']} km/h"
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.plotly_chart(
            plot_temperature_trend(selected_city),
            use_container_width=True
        )

    with col2:
        st.plotly_chart(
            plot_humidity_trend(selected_city),
            use_container_width=True
        )


# Air Quality Page
elif page == "🌫️ Air Quality":

    st.subheader(f"🌫️ Air Quality Analysis - {selected_city}")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "PM2.5",
        f"{latest_air['pm2_5']} µg/m³"
    )

    col2.metric(
        "PM10",
        f"{latest_air['pm10']} µg/m³"
    )

    col3.metric(
        "European AQI",
        f"{latest_air['european_aqi']}"
    )

    st.divider()

    st.plotly_chart(
        plot_air_quality_trend(selected_city),
        use_container_width=True
    )


# CO2 Emissions Page
elif page == "🌍 CO2 Emissions":

    st.subheader("🌍 Historical India CO2 Emissions Analysis")

    st.metric(
        "Latest Available Year",
        int(latest_co2["year"])
    )

    st.metric(
        "CO2 Emissions",
        f"{latest_co2['co2_emissions']:,.0f} Tonnes"
    )

    st.divider()

    st.plotly_chart(
        plot_co2_emissions_trend(),
        use_container_width=True
    )


# AI Temperature Prediction Page
elif page == "🤖 AI Temperature Prediction":

    st.subheader(f"🤖 AI Temperature Prediction - {selected_city}")

    st.write(
        "Our Machine Learning model predicts the temperature "
        "for the next hour using recent hourly weather data."
    )

    st.info(
        "Model: Random Forest Regressor | "
        "Prediction Horizon: Next 1 Hour"
    )

    if st.button("🔮 Generate Temperature Prediction"):

        with st.spinner("Fetching weather data and generating prediction..."):

            try:

                latest_data = get_latest_weather(selected_city)

                predicted_temperature = predict_temperature(selected_city)

                latest_record = latest_data.iloc[-1]

                prediction_time = (
                    latest_record["time"] + pd.Timedelta(hours=1)
                )

                st.success("Temperature prediction generated successfully!")

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Latest Hourly Temperature",
                    f"{latest_record['temperature']} °C"
                )

                col2.metric(
                    "Predicted Temperature",
                    f"{predicted_temperature} °C"
                )

                col3.metric(
                    "Temperature Change",
                    f"{round(predicted_temperature - latest_record['temperature'], 2)} °C"
                )

                st.divider()

                st.subheader("📅 Prediction Details")

                st.write("**Selected City:**", selected_city)

                st.write("**Prediction Time:**", prediction_time)

                st.write("**Model Used:** Random Forest Regressor")

                st.caption(
                    "Note: Predictions are model estimates based on "
                    "recent hourly Open-Meteo weather data. They are "
                    "not guaranteed actual future temperatures."
                )

            except Exception as error:

                st.error(
                    f"Unable to generate prediction: {error}"
                )


# Model Performance Page
elif page == "📈 Model Performance":

    st.subheader("📈 Machine Learning Model Performance")

    st.write(
        "Evaluation results of the Random Forest Temperature "
        "Prediction Model."
    )

    st.info(
        "Algorithm: Random Forest Regressor | "
        "Target: Next-hour temperature"
    )

    if st.button("📊 Evaluate Model Performance"):

        with st.spinner("Evaluating model performance..."):

            try:

                results = evaluate_model()

                st.success("Model Evaluation Completed!")

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Mean Absolute Error (MAE)",
                    f"{results['MAE']} °C"
                )

                col2.metric(
                    "Root Mean Squared Error (RMSE)",
                    f"{results['RMSE']} °C"
                )

                col3.metric(
                    "R² Score",
                    f"{results['R2 Score']}"
                )

                st.divider()

                st.subheader("📋 Model Information")

                st.write("**Algorithm:** Random Forest Regressor")

                st.write("**Target:** Next-hour temperature")

                st.write("**Evaluation:** Chronological test dataset")

                st.caption(
                    "These metrics describe performance on the "
                    "held-out test data. They are not a guarantee "
                    "of future prediction accuracy."
                )

            except Exception as error:

                st.error(f"Evaluation failed: {error}")


# Footer
st.divider()

st.caption(
    "Climate Impact Analytics | "
    "Data Sources: Open-Meteo and Our World in Data"
)
