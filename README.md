# Weather Prediction and Climate EDA Project

A comprehensive Python project for weather data collection, exploratory data analysis, and temperature prediction using machine learning models.

## 🌦️ Project Overview

This project collects weather data using web scraping and REST API, performs exploratory data analysis (EDA), and builds machine learning models to predict future weather conditions.

### Features
- **Data Collection**: Collects weather data for **8 major Nepal cities** (200+ records total)
  - Current weather + 5-day forecast for each city
  - Uses OpenWeatherMap API and BeautifulSoup
- **Data Processing**: Converts raw data to structured CSV format with feature engineering
- **EDA**: Comprehensive exploratory data analysis with multiple visualizations
- **Prediction Models**: Implements 3 different ML models for weather prediction:
  1. Linear Regression
  2. Random Forest Regressor
  3. Gradient Boosting Regressor
- **Interactive Format**: Jupyter Notebooks for step-by-step learning and visualization

## 📁 Project Structure

```
advpyproject/
│
├── data/                          # Data directory
│   ├── weather_raw.json          # Raw weather data from API
│   └── weather_data.csv          # Processed weather data
│
├── models/                        # Trained models directory
│   ├── linear_regression_model.pkl
│   ├── random_forest_model.pkl
│   ├── gradient_boosting_model.pkl
│   └── model_comparison.csv
│
├── visualizations/                # Visualization outputs
│   ├── temperature_analysis.png
│   ├── weather_conditions.png
│   ├── correlation_heatmap.png
│   ├── advanced_analysis.png
│   ├── model_predictions.png
│   └── model_residuals.png
│
├── logs/                          # Log files (created during execution)
│
├── 📓 JUPYTER NOTEBOOKS
├── 1_Data_Collection.ipynb       # Interactive data collection
├── 2_Data_Processing.ipynb       # Interactive data processing
├── 3_EDA_Visualization.ipynb     # Interactive EDA with visualizations
├── 4_Prediction_Models.ipynb     # Interactive model training
│
├── config.py                     # Configuration settings
├── JUPYTER_GUIDE.md              # Quick start guide for notebooks
├── requirements.txt              # Python dependencies
├── README.md                     # This file
└── .gitignore                    # Git ignore file
```

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Setup Steps

1. **Clone or navigate to the project directory**
   ```bash
   cd c:\Users\dell\Desktop\advpyproject
   ```

2. **Create and activate virtual environment** (if not already created)
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. **Install required packages**
   ```powershell
   pip install -r requirements.txt
   ```

4. **Launch Jupyter Notebook**
   ```powershell
   jupyter notebook
   ```
   This will open Jupyter in your browser, and you can start with `1_Data_Collection.ipynb`

---

## 💡 Why Jupyter Notebooks?

This project uses **Jupyter Notebooks** because they're ideal for data science:

✅ **Interactive Execution** - Run and test code cell by cell  
✅ **Inline Visualizations** - See all plots and charts directly in the notebook  
✅ **Rich Documentation** - Mix code, results, and explanations together  
✅ **Easy Experimentation** - Modify and re-run specific sections without starting over  
✅ **Educational** - Perfect for learning and understanding each step  
✅ **Debugging** - Inspect variables and outputs at any point  
✅ **Shareable** - Share notebooks with code and results included  

Perfect for weather data analysis, EDA, and machine learning experimentation!

## 📊 Usage

### 🎯 How to Run This Project

This project uses **Jupyter Notebooks** for interactive data science workflow.

**Start Jupyter Notebook:**
```powershell
jupyter notebook
```

**Run notebooks in order:**
1. `1_Data_Collection.ipynb` - Collect weather data from OpenWeatherMap API
2. `2_Data_Processing.ipynb` - Process and clean data, add features
3. `3_EDA_Visualization.ipynb` - Explore and visualize data patterns
4. `4_Prediction_Models.ipynb` - Train and compare 3 ML models

**In each notebook:**
- Click "Cell" → "Run All" to execute all cells, OR
- Press `Shift + Enter` to run cells one by one

See [`JUPYTER_GUIDE.md`](JUPYTER_GUIDE.md) for detailed instructions and tips.

## 🔑 API Configuration

The project uses **OpenWeatherMap API** for weather data collection.

**API Key**: `ff60413df19ad10280dec583b53f558a`
**Default Location**: Kathmandu, Nepal

### Available Nepal Cities
- Kathmandu (Capital)
- Pokhara
- Lalitpur
- Biratnagar
- Bharatpur
- Birgunj
- Dharan
- Hetauda

To change the city or API key, edit the configuration in:
- `config.py` (lines 4-18)
- `data_collection.py` (line 191-195)
- `main.py` (line 15-17)

```python
API_KEY = "your_api_key_here"
city = "Kathmandu"
country_code = "NP"
```

## 📈 Output Files

### Data Files
- **`data/weather_raw.json`**: Raw weather data from API
- **`data/weather_data.csv`**: Processed and cleaned weather data

### Visualizations
- **`temperature_analysis.png`**: Temperature trends and distributions
- **`weather_conditions.png`**: Humidity, pressure, wind speed analysis
- **`correlation_heatmap.png`**: Correlation between weather variables
- **`advanced_analysis.png`**: Advanced weather patterns
- **`model_predictions.png`**: Actual vs predicted temperature plots
- **`model_residuals.png`**: Residual analysis for all models

### Models
- **`linear_regression_model.pkl`**: Trained Linear Regression model
- **`random_forest_model.pkl`**: Trained Random Forest model
- **`gradient_boosting_model.pkl`**: Trained Gradient Boosting model
- **`model_comparison.csv`**: Performance comparison of all models

### Logs
- Execution logs for debugging and tracking

## 📊 Model Performance

The project trains and compares three regression models:

1. **Linear Regression**: Simple baseline model
2. **Random Forest**: Ensemble model with feature importance
3. **Gradient Boosting**: Advanced ensemble model

Metrics evaluated:
- RMSE (Root Mean Squared Error)
- MAE (Mean Absolute Error)
- R² Score (Coefficient of Determination)

## 🔍 Features

### Data Collection
- Current weather conditions
- 7-day weather forecast
- Multiple weather parameters:
  - Temperature (current, min, max, feels like)
  - Humidity
  - Pressure
  - Wind speed and direction
  - Cloudiness
  - Visibility
  - Weather conditions

### Data Processing
- Data cleaning and transformation
- Feature engineering:
  - Rolling averages
  - Lag features
  - Temporal features (day, month, year)
  - Weather encoding
  - Temperature ranges

### EDA Visualizations
- Temperature trends over time
- Weather condition distributions
- Correlation analysis
- Humidity, pressure, wind patterns
- Advanced weather analytics

### Prediction Models
- Three different ML algorithms
- Model comparison and evaluation
- Prediction visualizations
- Residual analysis
- Model persistence (saved to disk)

## 🛠️ Customization

### Change City in Nepal
Edit the city in `config.py` or scripts:
```python
city = "Pokhara"  # or any other Nepal city
country_code = "NP"
```

### Adjust Model Parameters
Modify model hyperparameters in `prediction_models.py`:
```python
RandomForestRegressor(n_estimators=200, max_depth=15)
```

### Add More Features
Extend feature engineering in `data_processing.py`:
```python
# Add custom features
df['custom_feature'] = df['temperature'] * df['humidity']
```

## 📝 Requirements

See `requirements.txt` for all dependencies:
- requests (API calls)
- beautifulsoup4 (web scraping)
- pandas (data manipulation)
- numpy (numerical operations)
- matplotlib (plotting)
- seaborn (statistical visualization)
- scikit-learn (machine learning)
- joblib (model persistence)
- jupyter (interactive notebooks)
- notebook (Jupyter notebook server)
- ipykernel (Python kernel for Jupyter)

## ⚠️ Troubleshooting

### API Key Issues
- Ensure your API key is valid
- Check if you've exceeded rate limits (60 calls/minute for free tier)

### Module Not Found
```powershell
pip install -r requirements.txt
```

### Virtual Environment Issues
```powershell
deactivate
.\venv\Scripts\Activate.ps1
```

### Data Not Found
Run notebooks in order:
1. First run `1_Data_Collection.ipynb` to collect data
2. Then run `2_Data_Processing.ipynb` to process
3. Then run `3_EDA_Visualization.ipynb` for analysis
4. Finally run `4_Prediction_Models.ipynb` for modeling

## 📚 Learning Outcomes

This project demonstrates:
- REST API integration
- Web scraping with BeautifulSoup
- Data preprocessing and feature engineering
- Exploratory data analysis
- Machine learning model development
- Model evaluation and comparison
- Python project structure and organization

## 🤝 Contributing

Feel free to fork this project and make improvements!

## 📄 License

This project is for educational purposes.

## 👨‍💻 Author

Advanced Python Project - Weather Prediction and Climate EDA

---

**Happy Coding! 🌦️📊🤖**
