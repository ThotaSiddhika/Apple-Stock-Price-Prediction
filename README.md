# 📈 Apple Stock Price Prediction
### Exploring Market Trends Through Time-Series Forecasting

Stock prices change over time, and understanding their possible future movement is an interesting challenge in data science.

In this project, I developed an Apple stock price forecasting application using time-series analysis and machine learning techniques. I experimented with different forecasting approaches and built an interactive **Streamlit application** that displays predicted stock prices for a selected number of future days.

## 🚀 Explore the Forecast

Want to see the application in action?
https://apple-stock-price-prediction-30days.streamlit.app/


## 🔍 What This Project Covers

- Analyzing historical Apple stock price data.
- Exploring time-series forecasting techniques.
- Comparing different forecasting models.
- Selecting an optimized SARIMA model for future predictions.
- Generating forecasts for up to 30 days.
- Presenting predicted prices through an interactive table and line chart.

## 📊 Forecasting Approach

Rather than depending on a single algorithm, I explored multiple approaches to understand how different models handle time-dependent stock data.

The models explored include:

| Model | Approach |
|---|---|
| ARIMA | Autoregressive Integrated Moving Average |
| SARIMA | Seasonal Autoregressive Integrated Moving Average |
| Random Forest | Tree-based machine learning |
| XGBoost | Gradient boosting machine learning |

After experimenting with these approaches, I used an optimized SARIMA model for the final forecasting application.

## ⚙️ Inside the Application

The application is built with Streamlit and provides a simple way to explore future price predictions.

**How it works:**

1. The saved forecasting model is loaded from `Apple_project.pkl`.
2. A sidebar slider allows users to choose the forecast period between 1 and 30 days.
3. The model generates predictions for the selected period.
4. Predicted values are organized into a Pandas DataFrame.
5. The application displays the forecast in a table and a line chart.

This makes the forecasting results easier to read and explore without running the model manually.

## 🗂️ Project Structure

```text
Apple-Stock-Price-Prediction/
│
├── app.py
├── Apple_project.pkl
├── requirements.txt
└── README.md
```

| File | Description |
|---|---|
| `app.py` | Streamlit application for generating and displaying forecasts |
| `Apple_project.pkl` | Saved forecasting model |
| `requirements.txt` | Required Python libraries |

## 🧰 Tools & Technologies

- **Python** – Main programming language
- **Streamlit** – Interactive web application
- **Pandas** – Organizing and handling forecast data
- **NumPy** – Numerical operations
- **Statsmodels** – Time-series forecasting with ARIMA and SARIMA
- **Scikit-learn** – Machine learning tools
- **Pickle** – Saving and loading the trained forecasting model

## 💻 Run the Application Locally

### 1. Install Python

Use a compatible Python environment.

### 2. Install the required libraries

```bash
pip install -r requirements.txt
```

### 3. Start the Streamlit application

```bash
streamlit run app.py
```

### 4. Open the application

Streamlit will provide a local URL in the terminal. Open that address in your browser to use the forecasting application.

## 🌱 What I Learned

This project helped me understand how time-series forecasting differs from traditional machine learning problems. I gained practical experience comparing forecasting models, working with SARIMA, saving trained models, and integrating predictions into a Streamlit application.

It also gave me a better understanding of how historical data can be used to explore possible future trends.

---

*From historical prices to future possibilities — exploring the power of time-series forecasting.*
