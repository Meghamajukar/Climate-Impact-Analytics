from analytics.eda import (
    get_weather_analysis_data,
    get_air_quality_analysis_data,
    get_co2_analysis_data
)
import plotly.express as px
# ```python


# Temperature Analysis Chart
def plot_temperature_trend(city=None):

    df = get_weather_analysis_data(city)

    fig = px.line(
        df,
        x="time",
        y="temperature",
        title=f"{city or 'All Cities'} Temperature Trend",
        markers=True,
        labels={
            "time": "Date and Time",
            "temperature": "Temperature (°C)"
        }
    )

    fig.update_layout(
        title_x=0.5,
        template="plotly_white"
    )

    return fig


# Humidity Analysis Chart
def plot_humidity_trend(city=None):

    df = get_weather_analysis_data(city)

    fig = px.line(
        df,
        x="time",
        y="humidity",
        title=f"{city or 'All Cities'} Humidity Trend",
        markers=True,
        labels={
            "time": "Date and Time",
            "humidity": "Humidity (%)"
        }
    )

    fig.update_layout(
        title_x=0.5,
        template="plotly_white"
    )

    return fig


# Air Quality Analysis Chart
def plot_air_quality_trend(city=None):

    df = get_air_quality_analysis_data(city)

    fig = px.line(
        df,
        x="time",
        y=["pm2_5", "pm10"],
        title=f"{city or 'All Cities'} Air Pollution Levels",
        markers=True,
        labels={
            "time": "Date and Time",
            "value": "Pollution Level (µg/m³)",
            "variable": "Pollutant"
        }
    )

    fig.update_layout(
        title_x=0.5,
        template="plotly_white"
    )

    return fig


# CO2 Emissions Analysis Chart
def plot_co2_emissions_trend():

    df = get_co2_analysis_data()

    df = df.sort_values("year")

    fig = px.line(
        df,
        x="year",
        y="co2_emissions",
        title="India Annual CO2 Emissions",
        markers=True,
        labels={
            "year": "Year",
            "co2_emissions": "CO2 Emissions (Tonnes)"
        }
    )

    fig.update_layout(
        title_x=0.5,
        template="plotly_white"
    )

    return fig


if __name__ == "__main__":

    plot_temperature_trend("Pune").show()

    plot_humidity_trend("Pune").show()

    plot_air_quality_trend("Pune").show()

    plot_co2_emissions_trend().show()
# ```
