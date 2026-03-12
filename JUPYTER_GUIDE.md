# 🚀 Quick Start Guide - Jupyter Notebooks

## Getting Started with Jupyter Notebooks

### 1. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 2. Launch Jupyter Notebook
```powershell
jupyter notebook
```

This will open Jupyter in your browser at `http://localhost:8888`

### 3. Run Notebooks in Order

Navigate to the notebooks and run them in sequence:

#### 📓 Notebook 1: Data Collection
**File**: `1_Data_Collection.ipynb`

What it does:
- Connects to OpenWeatherMap API
- Collects current weather for **8 major Nepal cities**:
  - Kathmandu, Pokhara, Lalitpur, Biratnagar, Bharatpur, Birgunj, Dharan, Hetauda
- Fetches 5-day forecast data for each city
- **Collects 200+ weather records** (approx. 41 records per city)
- Saves raw data to `data/weather_raw.json`

**How to run**: 
- Open the notebook
- Click "Cell" → "Run All" or press `Shift + Enter` on each cell
- Takes ~1-2 minutes to collect data from all cities

---

#### 📓 Notebook 2: Data Processing
**File**: `2_Data_Processing.ipynb`

What it does:
- Loads raw JSON data
- Cleans and transforms the data
- Adds temporal features (day, month, hour)
- Creates rolling averages and lag features
- Saves processed data to `data/weather_data.csv`

**How to run**: 
- Run after completing Notebook 1
- Execute all cells in order

---

#### 📓 Notebook 3: EDA & Visualization
**File**: `3_EDA_Visualization.ipynb`

What it does:
- Performs exploratory data analysis
- Creates temperature trend visualizations
- Analyzes weather patterns
- Generates correlation heatmaps
- Saves plots to `visualizations/` folder

**How to run**: 
- Run after completing Notebook 2
- All visualizations will appear inline in the notebook
- High-resolution images saved automatically

---

#### 📓 Notebook 4: Prediction Models
**File**: `4_Prediction_Models.ipynb`

What it does:
- Trains 3 machine learning models:
  1. Linear Regression
  2. Random Forest
  3. Gradient Boosting
- Compares model performance
- Generates prediction visualizations
- Saves models to `models/` folder

**How to run**: 
- Run after completing Notebook 3
- Training may take 1-2 minutes
- View results and comparisons inline

---

## 💡 Jupyter Tips

### Running Cells
- **Run current cell**: `Shift + Enter`
- **Run all cells**: Cell menu → Run All
- **Restart kernel**: Kernel menu → Restart & Clear Output

### Cell Types
- **Code cell**: Python code that executes
- **Markdown cell**: Text, documentation, explanations

### Useful Shortcuts
- `A`: Insert cell above
- `B`: Insert cell below
- `DD`: Delete cell
- `M`: Convert to Markdown
- `Y`: Convert to Code
- `Ctrl + S`: Save notebook

### Viewing Variables
After running cells, you can inspect variables:
```python
# View DataFrame
df.head()

# Check variable type
type(df)

# View statistics
df.describe()
```

### Installing Additional Packages
If you need more packages during the session:
```python
!pip install package_name
```

---

## 🎯 Expected Results

After running all 4 notebooks, you'll have:

### Data Files
- `data/weather_raw.json` - Raw weather data
- `data/weather_raw.csv` - Raw data in CSV format
- `data/weather_data.csv` - Processed data with features

### Visualizations
- `visualizations/temperature_analysis.png`
- `visualizations/weather_conditions.png`
- `visualizations/correlation_heatmap.png`
- `visualizations/advanced_analysis.png`
- `visualizations/model_predictions.png`
- `visualizations/model_residuals.png`
- `visualizations/model_comparison.png`

### Models
- `models/linear_regression_model.pkl`
- `models/random_forest_model.pkl`
- `models/gradient_boosting_model.pkl`
- `models/scaler.pkl`
- `models/model_comparison.csv`

---

## ⚠️ Troubleshooting

### Kernel Not Starting
```powershell
python -m ipykernel install --user
```

### Module Not Found Error
```powershell
pip install -r requirements.txt
```

### API Connection Error
- Check your internet connection
- Verify API key is valid
- Ensure you haven't exceeded rate limits (60 calls/minute)

### Visualizations Not Showing
Add this at the top of visualization cells:
```python
%matplotlib inline
```

---

**Happy Data Science! 📊🤖**
