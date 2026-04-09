import pandas as pd
from entise.core.generator import Generator
from entise.services.weather import OpenMeteoProvider

import tabula_handling

# Create TABULA structure
tabula_csv = pd.read_csv('./tabula_elements_mfh.csv')
tabula_structure = tabula_handling.create_tabula_structure(tabula_csv)

# Input building data
building_dict = [
    {
        'id': 'MFH_standard',  # Unique ID required for EnTiSE
        'building_type': 'MFH',
        'construction_year': 1970,  # Construction year
        'floor_area': 200,  # Floor area (m²)
        'floor_number': 3,  # Number of storeys
        'wall_area': 500,  # (m²)
        'window_area': 100,  # (m²)
        'roof_area': 220,  # (m²)
        'refurb_status': "tabula_de_standard_1_MFH"
    },
    {
        'id': 'MFH_retrofit',  # Unique ID required for EnTiSE
        'building_type': 'MFH',
        'construction_year': 1970,  # Construction year
        'floor_area': 200,  # Floor area (m²)
        'floor_number': 3,  # Number of storeys
        'wall_area': 500,  # (m²)
        'window_area': 100,  # (m²)
        'roof_area': 220,  # (m²)
        'refurb_status': "tabula_de_retrofit_1_MFH"
    },
    {
        'id': 'MFH_adv_retrofit',  # Unique ID required for EnTiSE
        'building_type': 'MFH',
        'construction_year': 1970,  # Construction year
        'floor_area': 200,  # Floor area (m²)
        'floor_number': 3,  # Number of storeys
        'wall_area': 500,  # (m²)
        'window_area': 100,  # (m²)
        'roof_area': 220,  # (m²)
        'refurb_status': "tabula_de_adv_retrofit_1_MFH"
    }
]
building_csv = pd.DataFrame(building_dict)

# Calculate RC values
building_csv[["resistance[K W-1]", "capacitance[J K-1]"]] = building_csv.apply(
    lambda row: tabula_handling.calculate_rc_values(tabula_structure, row), axis=1, result_type="expand"
)

entise_input = building_csv
entise_input["hvac"] = '1R1C'
entise_input["min_temperature[C]"] = 20.0
entise_input["max_temperature[C]"] = 24.0

# Get weather data
open_meteo = OpenMeteoProvider()
features = ["temperature_2m"]
weather_df = open_meteo.get_weather_data(47.779, 12.486,
                                         "2020-01-01", "2020-12-31",
                                         'Europe/Berlin',
                                         features=features)
data = {'weather': weather_df}

gen = Generator()
gen.add_objects(entise_input)

# Generate time series and summary
summary, dict_df = gen.generate(data)
print(summary)
