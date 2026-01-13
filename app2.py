import streamlit as st
import pickle
import pandas as pd


# page configuration

st.set_page_config(page_title= "Tesla Model Predictor", layout = 'centered')


st.title("Tesla Model Estimate Delivery Indicator")
st.markdown("Enter Details for the prediction")

# loading preprocessor
with open(r"preprocessor2.pkl" , 'rb') as f:
    preprocessor = pickle.load(f)

# loading model
with open(r"model2.pkl" , 'rb') as f:
    model = pickle.load(f)


# input form

with st.form("prediction_form"):
    st.subheader("Details")


    col1, col2 = st.columns(2)

    with col1:
        years=list(range(2015,2025))
        Year = st.selectbox("Year",years)
        st.write("selected Year:",Year)
        
        month=list(range(1,12))
        Month = st.selectbox("Month",month)
        st.write("Selected month",month)

        Region = st.selectbox("Region",
                                options= ["Europe", "Asia","North America","Middle East"
                                                    ])

        Model = st.selectbox("Model",
                              options= ["Model S", "Model X","Model 3","Cybertruck","Model Y"])

        Production_Units = st.number_input("Production Units (0-100)", min_value= 0, max_value= 100, value= 70)
        

        Avg_Price_USD = st.number_input("Average Price in USD (0-100)", min_value=0, max_value=100, value=70)
 

    with col2:

        Battery_Capacity_kWh = st.number_input("Battery Capacity in KWH (0-100)", min_value=0, max_value=100, value=70)

        Range_km = st.number_input("Range in KM (0-100)", min_value=0, max_value=100, value=70)

        CO2_Saved_tons = st.number_input("CO2 Saved Tons (0-100)", min_value=0, max_value=100, value=70)

        Source_Type = st.selectbox("Source Type",
                              options= ["Interpolated (Month)", "Official (Quarter)","Estimated (Region)"]) 

        Charging_Stations = st.number_input("Charging stations (0-100)", min_value=0, max_value=100, value=70)                  


    # st.markdown('---')
    # st.subheader("Other Details")


    # c1, c2 = st.columns(2)
    # with c1:
    #     emp_test_percentage = st.number_input("Employee Test Percentage (0-100)", min_value= 0, max_value= 100, value= 70)

    # with c2:
    #     skills_match_percent = st.number_input("Skills Match Percentage (0-100)", min_value= 0, max_value= 100, value= 70)
       
    #     interview_score = st.number_input("Interview Score (0-100)", min_value= 0, max_value= 100, value= 70)
   
    submit_btn = st.form_submit_button("Predict Placed or Not", type= 'primary')


# prediction logic

if submit_btn:
    # prepare dataframe
    input_data = pd.DataFrame({
        'Year': [Year],
        'Month': [Month],
        'Region': [Region],
        'Model': [Model],
        'Production Units': [Production_Units],
        'Average Price in USD': [Avg_Price_USD],
        'Battery Capacity in KWH': [Battery_Capacity_kWh],
        'Range in KM': [Range_km],
        'CO2 Saved Tons': [CO2_Saved_tons],
        'Source Type': [Source_Type],
        'Charging stations': [Charging_Stations],
    }
    )

    # preprocessing data
    data_scaled = preprocessor.transform(input_data)

    # predict

    prediction = model.predict(data_scaled)

    # display result

    st.success("Estimated Status: **{:.2f}**".format(prediction[0]))