import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
from statsmodels.tsa.seasonal import seasonal_decompose

# Generate synthetic data
np.random.seed(42)
dates = pd.date_range(start='2022-01-01', end='2023-12-31', freq='W')
products = ['Product_A', 'Product_B', 'Product_C']
data = []

for product in products:
    for date in dates:
        # Simulate sales with some trend and seasonality
        base_sales = 50 + (date.year - 2022) * 10  # Trend
        seasonal_factor = np.sin(2 * np.pi * date.dayofyear / 365) * 20 # Seasonality
        random_noise = np.random.normal(0, 10)
        sales = max(0, base_sales + seasonal_factor + random_noise) # Ensure sales are non-negative

        data.append([date, product, sales])

df = pd.DataFrame(data, columns=['Date', 'Product', 'Sales'])
df['Date'] = pd.to_datetime(df['Date'])

# Feature Engineering
df['WeekOfYear'] = df['Date'].dt.isocalendar().week.astype(int)
df['Month'] = df['Date'].dt.month
df['Year'] = df['Date'].dt.year
df['DayOfWeek'] = df['Date'].dt.dayofweek

# Product Encoding (Simple one-hot encoding for demonstration)
df = pd.get_dummies(df, columns=['Product'], drop_first=True)

# Time Series Decomposition (Example for Product A)
product_a_data = df[df['Product_Product_B'] == 0][df['Product_Product_C']==0].set_index('Date')['Sales']
decomposition = seasonal_decompose(product_a_data, model='additive', period=52) # Assuming yearly seasonality

# Visualization of Decomposition
plt.figure(figsize=(12,8))
plt.subplot(411)
plt.plot(decomposition.observed, label='Observed')
plt.legend(loc='upper left')
plt.subplot(412)
plt.plot(decomposition.trend, label='Trend')
plt.legend(loc='upper left')
plt.subplot(413)
plt.plot(decomposition.seasonal, label='Seasonal')
plt.legend(loc='upper left')
plt.subplot(414)
plt.plot(decomposition.resid, label='Residuals')
plt.legend(loc='upper left')
plt.suptitle('Time Series Decomposition for Product A')
plt.tight_layout()
plt.subplots_adjust(top=0.9)
plt.show()

# Model Training (Linear Regression for demonstration)
X = df[['WeekOfYear', 'Month', 'Year', 'DayOfWeek', 'Product_Product_B', 'Product_Product_C']]
y = df['Sales']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)

# Prediction
y_pred = model.predict(X_test)

# Evaluation
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
print(f'RMSE: {rmse}')

# Future Date Prediction (Example: Next 4 weeks)
last_date = df['Date'].max()
future_dates = pd.date_range(start=last_date + pd.Timedelta(days=7), periods=4, freq='W')
future_data = []

for date in future_dates:
    future_data.append({
        'Date': date,
        'WeekOfYear': date.isocalendar().week,
        'Month': date.month,
        'Year': date.year,
        'DayOfWeek': date.dayofweek,
        'Product_Product_B': 0,
        'Product_Product_C': 0
    })

future_df = pd.DataFrame(future_data)
X_future = future_df[['WeekOfYear', 'Month', 'Year', 'DayOfWeek', 'Product_Product_B', 'Product_Product_C']]
future_predictions = model.predict(X_future)

print("Future Predictions for Product A:")
for i, date in enumerate(future_dates):
    print(f"{date}: {future_predictions[i]:.2f}")