import pandas as pd


def get_co2_data():

    url = "https://ourworldindata.org/grapher/annual-co2-emissions-per-country.csv?v=1&csvType=full&useColumnShortNames=false"

    df = pd.read_csv(
        url,
        storage_options={
            "User-Agent": "Our World In Data data fetch/1.0"
        }
    )

    india_data = df[df["Entity"] == "India"].copy()

    india_data = india_data[[
        "Entity",
        "Year",
        "Annual CO₂ emissions"
    ]]

    india_data = india_data.rename(columns={
        "Entity": "Country",
        "Annual CO₂ emissions": "CO2_Emissions"
    })

    return india_data


if __name__ == "__main__":
    print(get_co2_data().tail(10))
