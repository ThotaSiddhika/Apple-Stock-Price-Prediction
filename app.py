import warnings
import pickle
from pathlib import Path
import numpy as np
import pandas as pd
import streamlit as st

warnings.filterwarnings('ignore')

st.set_page_config(page_title="Apple Stock Price Prediction", layout="centered")
st.title('Apple Stock Price Prediction')

# Make sure the filename below matches your exact .pkl file name (with space or underscore)
MODEL_PATH = Path(__file__).parent / "Apple_project.pkl"

@st.cache_resource
def load_model():
    with open(MODEL_PATH, 'rb') as file:
        return pickle.load(file)

final_model = load_model()

def user_input_parameter():
    forecast_days = st.sidebar.slider("Select Forecast Days", min_value=1, max_value=30, value=7)
    return forecast_days

forecast_days = user_input_parameter()

# Generate predictions
try:
    fut_pred = final_model.forecast(steps=forecast_days)
except AttributeError:
    final_fit = final_model.fit()
    fut_pred = final_fit.forecast(steps=forecast_days)

# Convert NumPy array into a clean Pandas DataFrame (NO .to_frame() used here!)
forecast_df = pd.DataFrame(
    np.array(fut_pred).reshape(-1, 1),
    index=[f"Day {i+1}" for i in range(forecast_days)],
    columns=["Forecasted Price"]
)

st.subheader("Future Stock Price Forecast")
st.dataframe(forecast_df, use_container_width=True)

st.subheader('Forecast Graph')
st.line_chart(forecast_df)