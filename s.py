# import pandas as pd
# import streamlit as st
# import joblib
# import datetime

# model=joblib.load("Random_forest_model (2).pkl")#loading the model
# st.title("Energy consumption predictor")


# model_columns = [
#     'num_occupants',
#     'house_size_sqft',
#     'monthly_income',
#     'outside_temp_celsius',
#     'year',
#     'month',
#     'day',
#     'season',
#     'heating_type_Electric',
#     'heating_type_Gas',
#     'heating_type_None',
#     'cooling_type_AC',
#     'cooling_type_Fan',
#     'cooling_type_None',
#     'manual_override_Y',
#     'manual_override_N',
#     'is_weekend',
#     'temp_above_avg',
#     'income_per_person',
#     'square_feet_per_person',
#     'high_income_flag',
#     'low_temp_flag',
#     'season_spring',
#     'season_summer',
#     'season_fall',
#     'season_winter',
#     'day_of_week_0',
#     'day_of_week_6',
#     'energy_star_home'
# ]#schema

# num_occupants=st.number_input("Number of Occupants",min_value=3,value=5)
# house_size_sqft=st.number_input("house_size_sqft",min_value=1000,value=5000)
# monthly_income=st.number_input("monthly_income",min_value=10000,value=100000)
# outside_temp_celsius=st.number_input("outside_temp_celsius",min_value=22,value=46)
# year=st.number_input("year",min_value=2000,value=2060)
# month=st.number_input("month",min_value=1,value=12)
# day=st.number_input("day",min_value=1,value=31)
# obj=datetime.date(year,month,day)
# day_of_week=obj.weekday()

# if month in [12,1,2]:
#     season_label="winter"
# elif month in [3,4,5]:
#     season_label="summer"
# elif month in [6,7,8]:
#     season_label="Rain"
# elif month in [9,10,11] :
#     season_label="spring"
# heating_type=st.selectbox("Heating types",["Electric","Gas","None"])
# cooling_type=st.selectbox("cooling types",["AC","Fan","None"])

# manual_override=st.radio("manual override",["Y","N"])
# energy_star_home=st.checkbox("certified home",value=False)
# #derived  parameters
# is_weekend=int(day_of_week>=5)
# temp_above_avg=int(outside_temp_celsius)
# income_per_person=monthly_income/num_occupants
# square_feet_per_person=house_size_sqft/num_occupants
# high_income_flag=int(monthly_income>40000)
# low_temp_flag=int(outside_temp_celsius<28)


# input={
#     'num_occupants':num_occupants,
#     'house_size_sqft':house_size_sqft,
#     'monthly_income':monthly_income,
#     'outside_temp_celsius':outside_temp_celsius,
#     'year':year,
#     'month':month,
#     'day':day,
#     'season':{'winter':1,'summer':2,'rain':3,'spring':4}[season_label],
#     'heating_type_Electric':int(heating_type=="Electric"),
#     'heating_type_Gas': int(heating_type=="Gas"),
#     'heating_type_None':int(heating_type=="None"),
#     'cooling_type_AC':int(cooling_type=="AC"),
#     'cooling_type_Fan':int(cooling_type=="Fan"),
#     'cooling_type_None':int(cooling_type=="None"),
#     'manual_override_Y':int(manual_override=="Y"),
#     'manual_override_N':int(manual_override=="N"),
#     'is_weekend':is_weekend,
#     'temp_above_avg':temp_above_avg,
#     'income_per_person':income_per_person,
#     'square_feet_per_person':square_feet_per_person,
#     'high_income_flag':high_income_flag,
#     'low_temp_flag':low_temp_flag,
#     'season_spring':int(season_label=='spring'),
#     'season_summer':int(season_label=='summer'),
#     'season_fall':int(season_label=='rain'),
#     'season_winter':int(season_label=='winter'),
#     'day_of_week_0':int(day_of_week==0),
#     'day_of_week_6':int(day_of_week==6),
#     'energy_star_home':energy_star_home

# }
# input_df=pd.DataFrame([input])
# input_df=input_df[model_columns]

# if st.button(label="predict"):
#     prediction=model.predict(input_df)[0]
#     st.success(f"prediction{prediction:.2f}")




# 2 code
# import pandas as pd
# import streamlit as st
# import joblib
# import datetime

# # Load model
# model = joblib.load("Random_forest_model (2).pkl")

# # Expected model columns
# model_columns = [
#     'num_occupants', 'house_size_sqft', 'monthly_income', 'outside_temp_celsius',
#     'year', 'month', 'day', 'season', 'heating_type_Electric', 'heating_type_Gas',
#     'heating_type_None', 'cooling_type_AC', 'cooling_type_Fan', 'cooling_type_None',
#     'manual_override_Y', 'manual_override_N', 'is_weekend', 'temp_above_avg',
#     'income_per_person', 'square_feet_per_person', 'high_income_flag', 'low_temp_flag',
#     'season_spring', 'season_summer', 'season_fall', 'season_winter',
#     'day_of_week_0', 'day_of_week_6', 'energy_star_home'
# ]

# # App layout
# st.set_page_config(layout="wide")
# st.title("🏠 Energy Consumption Predictor Dashboard")

# # Sidebar inputs
# st.sidebar.header("🔧 Input Parameters")
# num_occupants = st.sidebar.number_input("Number of Occupants", min_value=1, value=5)
# house_size_sqft = st.sidebar.number_input("House Size (sqft)", min_value=500, value=2500)
# monthly_income = st.sidebar.number_input("Monthly Income", min_value=1000, value=50000)
# outside_temp_celsius = st.sidebar.number_input("Outside Temperature (°C)", min_value=-10, value=30)
# year = st.sidebar.number_input("Year", min_value=2020, value=2025)
# month = st.sidebar.number_input("Month", min_value=1, max_value=12, value=8)
# day = st.sidebar.number_input("Day", min_value=1, max_value=31, value=15)

# # Date and derived features
# obj = datetime.date(year, month, day)
# day_of_week = obj.weekday()

# # Season logic
# if month in [12, 1, 2]:
#     season_label = "winter"
# elif month in [3, 4, 5]:
#     season_label = "summer"
# elif month in [6, 7, 8]:
#     season_label = "fall"
# else:
#     season_label = "spring"

# heating_type = st.sidebar.selectbox("Heating Type", ["Electric", "Gas", "None"])
# cooling_type = st.sidebar.selectbox("Cooling Type", ["AC", "Fan", "None"])
# manual_override = st.sidebar.radio("Manual Override", ["Y", "N"])
# energy_star_home = st.sidebar.checkbox("Energy Star Certified Home", value=False)

# # Derived features
# is_weekend = int(day_of_week >= 5)
# temp_above_avg = int(outside_temp_celsius > 28)
# income_per_person = monthly_income / num_occupants
# square_feet_per_person = house_size_sqft / num_occupants
# high_income_flag = int(monthly_income > 40000)
# low_temp_flag = int(outside_temp_celsius < 20)

# # Input dictionary
# input_data = {
#     'num_occupants': num_occupants,
#     'house_size_sqft': house_size_sqft,
#     'monthly_income': monthly_income,
#     'outside_temp_celsius': outside_temp_celsius,
#     'year': year,
#     'month': month,
#     'day': day,
#     'season': {'winter': 1, 'summer': 2, 'fall': 3, 'spring': 4}[season_label],
#     'heating_type_Electric': int(heating_type == "Electric"),
#     'heating_type_Gas': int(heating_type == "Gas"),
#     'heating_type_None': int(heating_type == "None"),
#     'cooling_type_AC': int(cooling_type == "AC"),
#     'cooling_type_Fan': int(cooling_type == "Fan"),
#     'cooling_type_None': int(cooling_type == "None"),
#     'manual_override_Y': int(manual_override == "Y"),
#     'manual_override_N': int(manual_override == "N"),
#     'is_weekend': is_weekend,
#     'temp_above_avg': temp_above_avg,
#     'income_per_person': income_per_person,
#     'square_feet_per_person': square_feet_per_person,
#     'high_income_flag': high_income_flag,
#     'low_temp_flag': low_temp_flag,
#     'season_spring': int(season_label == 'spring'),
#     'season_summer': int(season_label == 'summer'),
#     'season_fall': int(season_label == 'fall'),
#     'season_winter': int(season_label == 'winter'),
#     'day_of_week_0': int(day_of_week == 0),
#     'day_of_week_6': int(day_of_week == 6),
#     'energy_star_home': int(energy_star_home)
# }

# # Create DataFrame and align columns
# input_df = pd.DataFrame([input_data])
# missing_cols = set(model_columns) - set(input_df.columns)
# for col in missing_cols:
#     input_df[col] = 0  # Fill missing columns with default value
# input_df = input_df[model_columns]

# # Prediction
# if st.button("🔍 Predict Energy Consumption"):
#     prediction = model.predict(input_df)[0]
#     st.metric(label="🔋 Predicted Energy Consumption (kWh)", value=f"{prediction:.2f}")

#     # Summary
#     st.subheader("📊 Summary of Inputs")
#     col1, col2 = st.columns(2)
#     with col1:
#         st.write("### Household Info")
#         st.write(f"- Occupants: {num_occupants}")
#         st.write(f"- House Size: {house_size_sqft} sqft")
#         st.write(f"- Monthly Income: ₹{monthly_income}")
#         st.write(f"- Income per Person: ₹{income_per_person:.2f}")
#         st.write(f"- Sqft per Person: {square_feet_per_person:.2f}")
#     with col2:
#         st.write("### Environmental & System Info")
#         st.write(f"- Outside Temp: {outside_temp_celsius}°C")
#         st.write(f"- Season: {season_label.capitalize()}")
#         st.write(f"- Weekend: {'Yes' if is_weekend else 'No'}")
#         st.write(f"- Heating: {heating_type}")
#         st.write(f"- Cooling: {cooling_type}")
#         st.write(f"- Manual Override: {manual_override}")
#         st.write(f"- Energy Star Home: {'Yes' if energy_star_home else 'No'}")

#     # Derived flags chart
#     st.subheader("📈 Derived Feature Flags")
#     flags = {
#         "High Income": high_income_flag,
#         "Low Temp": low_temp_flag,
#         "Weekend": is_weekend,
#         "Temp Above Avg": temp_above_avg
#     }
#     st.bar_chart(pd.DataFrame.from_dict(flags, orient='index', columns=['Flag']))



# import pandas as pd
# import streamlit as st
# import joblib
# import datetime
# import altair as alt

# # Load model
# model = joblib.load("Random_forest_model (2).pkl")

# # Expected model columns
# model_columns = [
#     'num_occupants', 'house_size_sqft', 'monthly_income', 'outside_temp_celsius',
#     'year', 'month', 'day', 'season', 'heating_type_Electric', 'heating_type_Gas',
#     'heating_type_None', 'cooling_type_AC', 'cooling_type_Fan', 'cooling_type_None',
#     'manual_override_Y', 'manual_override_N', 'is_weekend', 'temp_above_avg',
#     'income_per_person', 'square_feet_per_person', 'high_income_flag', 'low_temp_flag',
#     'season_spring', 'season_summer', 'season_fall', 'season_winter',
#     'day_of_week_0', 'day_of_week_6', 'energy_star_home'
# ]

# # Set page config
# st.set_page_config(layout="wide", page_title="Energy Predictor", page_icon="🔋")

# # 🌄 Background image
# def set_background(image_url):
#     st.markdown(
#         f"""
#         <style>
#         .stApp {{
#             background-image: url("{image_url}");
#             background-size: cover;
#             background-position: center;
#             background-repeat: no-repeat;
#             background-attachment: fixed;
#         }}
#         </style>
#         """,
#         unsafe_allow_html=True
#     )

# set_background("https://images.unsplash.com/photo-1600585154340-be6161a56a0c")

# # 🎨 Custom styling
# st.markdown("""
#     <style>
#     .sidebar .sidebar-content {
#         background-color: #f0f2f6;
#     }
#     h1 {
#         color: #2e8b57;
#     }
#     .metric {
#         font-size: 24px;
#         color: #ff6347;
#     }
#     </style>
# """, unsafe_allow_html=True)

# # Title
# st.title("🏠 Energy Consumption Predictor Dashboard")

# # 📁 Optional CSV upload
# uploaded_file = st.sidebar.file_uploader("Upload CSV (optional)", type=["csv"])
# if uploaded_file:
#     df = pd.read_csv(uploaded_file)
#     st.subheader("📄 Uploaded Data Preview")
#     st.dataframe(df.head())

# # 🔧 Sidebar inputs
# st.sidebar.header("Input Parameters")
# num_occupants = st.sidebar.number_input("Number of Occupants", min_value=1, value=5)
# house_size_sqft = st.sidebar.number_input("House Size (sqft)", min_value=500, value=2500)
# monthly_income = st.sidebar.number_input("Monthly Income", min_value=1000, value=50000)
# outside_temp_celsius = st.sidebar.number_input("Outside Temperature (°C)", min_value=-10, value=30)

# # 📅 Date picker
# selected_date = st.sidebar.date_input("Select Date", datetime.date.today())
# year = selected_date.year
# month = selected_date.month
# day = selected_date.day
# day_of_week = selected_date.weekday()

# # Season logic
# if month in [12, 1, 2]:
#     season_label = "winter"
# elif month in [3, 4, 5]:
#     season_label = "summer"
# elif month in [6, 7, 8]:
#     season_label = "fall"
# else:
#     season_label = "spring"

# heating_type = st.sidebar.selectbox("Heating Type", ["Electric", "Gas", "None"])
# cooling_type = st.sidebar.selectbox("Cooling Type", ["AC", "Fan", "None"])
# manual_override = st.sidebar.radio("Manual Override", ["Y", "N"])
# energy_star_home = st.sidebar.checkbox("Energy Star Certified Home", value=False)

# # Derived features
# is_weekend = int(day_of_week >= 5)
# temp_above_avg = int(outside_temp_celsius > 28)
# income_per_person = monthly_income / num_occupants
# square_feet_per_person = house_size_sqft / num_occupants
# high_income_flag = int(monthly_income > 40000)
# low_temp_flag = int(outside_temp_celsius < 20)

# # Input dictionary
# input_data = {
#     'num_occupants': num_occupants,
#     'house_size_sqft': house_size_sqft,
#     'monthly_income': monthly_income,
#     'outside_temp_celsius': outside_temp_celsius,
#     'year': year,
#     'month': month,
#     'day': day,
#     'season': {'winter': 1, 'summer': 2, 'fall': 3, 'spring': 4}[season_label],
#     'heating_type_Electric': int(heating_type == "Electric"),
#     'heating_type_Gas': int(heating_type == "Gas"),
#     'heating_type_None': int(heating_type == "None"),
#     'cooling_type_AC': int(cooling_type == "AC"),
#     'cooling_type_Fan': int(cooling_type == "Fan"),
#     'cooling_type_None': int(cooling_type == "None"),
#     'manual_override_Y': int(manual_override == "Y"),
#     'manual_override_N': int(manual_override == "N"),
#     'is_weekend': is_weekend,
#     'temp_above_avg': temp_above_avg,
#     'income_per_person': income_per_person,
#     'square_feet_per_person': square_feet_per_person,
#     'high_income_flag': high_income_flag,
#     'low_temp_flag': low_temp_flag,
#     'season_spring': int(season_label == 'spring'),
#     'season_summer': int(season_label == 'summer'),
#     'season_fall': int(season_label == 'fall'),
#     'season_winter': int(season_label == 'winter'),
#     'day_of_week_0': int(day_of_week == 0),
#     'day_of_week_6': int(day_of_week == 6),
#     'energy_star_home': int(energy_star_home)
# }

# # Create DataFrame and align columns
# input_df = pd.DataFrame([input_data])
# missing_cols = set(model_columns) - set(input_df.columns)
# for col in missing_cols:
#     input_df[col] = 0
# input_df = input_df[model_columns]

# # 🔍 Prediction
# if st.button("Predict Energy Consumption"):
#     prediction = model.predict(input_df)[0]
#     st.metric(label="🔋 Predicted Energy Consumption (kWh)", value=f"{prediction:.2f}")

#     # 🧠 Confidence (if supported)
#     if hasattr(model, "predict_proba"):
#         proba = model.predict_proba(input_df)[0]
#         st.write("🔍 Prediction Confidence")
#         st.progress(proba.max())

#     # 📊 Summary
#     st.subheader("📊 Summary of Inputs")
#     col1, col2 = st.columns(2)
#     with col1:
#         st.write("### Household Info")
#         st.write(f"- Occupants: {num_occupants}")
#         st.write(f"- House Size: {house_size_sqft} sqft")
#         st.write(f"- Monthly Income: ₹{monthly_income}")
#         st.write(f"- Income per Person: ₹{income_per_person:.2f}")
#         st.write(f"- Sqft per Person: {square_feet_per_person:.2f}")
#     with col2:
#         st.write("### Environmental & System Info")
#         st.write(f"- Outside Temp: {outside_temp_celsius}°C")
#         st.write(f"- Season: {season_label.capitalize()}")
#         st.write(f"- Weekend: {'Yes' if is_weekend else 'No'}")
#         st.write(f"- Heating: {heating_type}")
#         st.write(f"- Cooling: {cooling_type}")
#         st.write(f"- Manual Override: {manual_override}")
#         st.write(f"- Energy Star Home: {'Yes' if energy_star_home else 'No'}")

#     # 📈 Derived Feature Flags
#     st.subheader("📈 Derived Feature Flags")
#     flags = {
#         "High Income": high_income_flag,
#         "Low Temp": low_temp_flag,
#         "Weekend": is_weekend,
#         "Temp Above Avg": temp_above_avg
#     }
#     chart_data = pd.DataFrame({
#         'Feature': list(flags.keys()),
#         'Value': list(flags.values())
#     })
#     chart = alt.Chart(chart_data).mark_bar().encode(
#         x='Feature',
#         y='Value',
#         color='Feature'
#     ).properties(title="Derived Feature Flags")
#     st.altair_chart(chart, use_container_width=True)

import pandas as pd
import streamlit as st
import joblib
import datetime
import altair as alt

# Load model
model = joblib.load("Random_forest_model (2).pkl")

# Expected model columns
model_columns = [
    'num_occupants', 'house_size_sqft', 'monthly_income', 'outside_temp_celsius',
    'year', 'month', 'day', 'season', 'heating_type_Electric', 'heating_type_Gas',
    'heating_type_None', 'cooling_type_AC', 'cooling_type_Fan', 'cooling_type_None',
    'manual_override_Y', 'manual_override_N', 'is_weekend', 'temp_above_avg',
    'income_per_person', 'square_feet_per_person', 'high_income_flag', 'low_temp_flag',
    'season_spring', 'season_summer', 'season_fall', 'season_winter',
    'day_of_week_0', 'day_of_week_6', 'energy_star_home'
]

# Set page config
st.set_page_config(layout="wide", page_title="Energy Predictor", page_icon="🔋")

# 🌄 Background image selector
def set_background(image_url):
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("{image_url}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

# Sidebar background selector
bg_choice = st.sidebar.selectbox("Choose Background", ["Nature", "City", "Abstract"])
bg_urls = {
    "Nature": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQ-zZPC6zVK8zTTlwjmKFdYIwAbJ8y4dEnkeQ&s",
    "City": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcReIfixWG7I_ZBSmdDO05p6w1RaTFi9Zsn0bw&s",
    "Abstract": "https://st.depositphotos.com/12585028/59772/i/450/depositphotos_597724074-stock-photo-modern-house-black-solar-panels.jpg"
}
set_background(bg_urls[bg_choice])

# 🎨 Custom styling
st.markdown("""
    <style>
    .sidebar .sidebar-content {
        background-color: #f0f2f6;
    }
    h1 {
        color: black;
    }
    .metric {
        font-size: 24px;
        color: #ff6347;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.title("🏠 Energy Consumption Predictor Dashboard")

# 📁 Optional CSV upload
uploaded_file = st.sidebar.file_uploader("Upload CSV (optional)", type=["csv"])
if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.subheader("📄 Uploaded Data Preview")
    st.dataframe(df.head())

# 🔧 Sidebar inputs
st.sidebar.header("Input Parameters")
num_occupants = st.sidebar.number_input("Number of Occupants", min_value=1, value=5)
house_size_sqft = st.sidebar.number_input("House Size (sqft)", min_value=500, value=2500)
monthly_income = st.sidebar.number_input("Monthly Income", min_value=1000, value=50000)
outside_temp_celsius = st.sidebar.number_input("Outside Temperature (°C)", min_value=-10, value=30)

# 📅 Date picker
selected_date = st.sidebar.date_input("Select Date", datetime.date.today())
year = selected_date.year
month = selected_date.month
day = selected_date.day
day_of_week = selected_date.weekday()

# Season logic
if month in [12, 1, 2]:
    season_label = "winter"
elif month in [3, 4, 5]:
    season_label = "summer"
elif month in [6, 7, 8]:
    season_label = "fall"
else:
    season_label = "spring"

heating_type = st.sidebar.selectbox("Heating Type", ["Electric", "Gas", "None"])
cooling_type = st.sidebar.selectbox("Cooling Type", ["AC", "Fan", "None"])
manual_override = st.sidebar.radio("Manual Override", ["Y", "N"])
energy_star_home = st.sidebar.checkbox("Energy Star Certified Home", value=False)

# Derived features
is_weekend = int(day_of_week >= 5)
temp_above_avg = int(outside_temp_celsius > 28)
income_per_person = monthly_income / num_occupants
square_feet_per_person = house_size_sqft / num_occupants
high_income_flag = int(monthly_income > 40000)
low_temp_flag = int(outside_temp_celsius < 20)

# Input dictionary
input_data = {
    'num_occupants': num_occupants,
    'house_size_sqft': house_size_sqft,
    'monthly_income': monthly_income,
    'outside_temp_celsius': outside_temp_celsius,
    'year': year,
    'month': month,
    'day': day,
    'season': {'winter': 1, 'summer': 2, 'fall': 3, 'spring': 4}[season_label],
    'heating_type_Electric': int(heating_type == "Electric"),
    'heating_type_Gas': int(heating_type == "Gas"),
    'heating_type_None': int(heating_type == "None"),
    'cooling_type_AC': int(cooling_type == "AC"),
    'cooling_type_Fan': int(cooling_type == "Fan"),
    'cooling_type_None': int(cooling_type == "None"),
    'manual_override_Y': int(manual_override == "Y"),
    'manual_override_N': int(manual_override == "N"),
    'is_weekend': is_weekend,
    'temp_above_avg': temp_above_avg,
    'income_per_person': income_per_person,
    'square_feet_per_person': square_feet_per_person,
    'high_income_flag': high_income_flag,
    'low_temp_flag': low_temp_flag,
    'season_spring': int(season_label == 'spring'),
    'season_summer': int(season_label == 'summer'),
    'season_fall': int(season_label == 'fall'),
    'season_winter': int(season_label == 'winter'),
    'day_of_week_0': int(day_of_week == 0),
    'day_of_week_6': int(day_of_week == 6),
    'energy_star_home': int(energy_star_home)
}

# Create DataFrame and align columns
input_df = pd.DataFrame([input_data])
missing_cols = set(model_columns) - set(input_df.columns)
for col in missing_cols:
    input_df[col] = 0
input_df = input_df[model_columns]

# 🔍 Prediction
if st.button("Predict Energy Consumption"):
    prediction = model.predict(input_df)[0]
    st.metric(label="🔋 Predicted Energy Consumption (kWh)", value=f"{prediction:.2f}")

    # 🧠 Confidence (if supported)
    if hasattr(model, "predict_proba"):
        proba = model.predict_proba(input_df)[0]
        st.write("🔍 Prediction Confidence")
        st.progress(proba.max())

    # 📊 Summary
    st.subheader("📊 Summary of Inputs")
    col1, col2 = st.columns(2)
    with col1:
        st.write("### Household Info")
        st.write(f"- Occupants: {num_occupants}")
        st.write(f"- House Size: {house_size_sqft} sqft")
        st.write(f"- Monthly Income: ₹{monthly_income}")
        st.write(f"- Income per Person: ₹{income_per_person:.2f}")
        st.write(f"- Sqft per Person: {square_feet_per_person:.2f}")
    with col2:
        st.write("### Environmental & System Info")
        st.write(f"- Outside Temp: {outside_temp_celsius}°C")
        st.write(f"- Season: {season_label.capitalize()}")
        st.write(f"- Weekend: {'Yes' if is_weekend else 'No'}")
        st.write(f"- Heating: {heating_type}")
        st.write(f"- Cooling: {cooling_type}")
        st.write(f"- Manual Override: {manual_override}")
        st.write(f"- Energy Star Home: {'Yes' if energy_star_home else 'No'}")

    # 📈 Derived Feature Flags
    st.subheader("📈 Derived Feature Flags")
    flags = {
        "High Income": high_income_flag,
        "Low Temp": low_temp_flag,
        "Weekend": is_weekend,
        "Temp Above Avg": temp_above_avg
    }
    chart_data = pd.DataFrame({
        'Feature': list(flags.keys()),
        'Value': list(flags.values())
    })
    chart = alt.Chart(chart_data).mark_bar().encode(
        x='Feature',
        y='Value',
        color='Feature'
    ).properties(title="Derived Feature Flags")
    st.altair_chart(chart, use_container_width=True)

