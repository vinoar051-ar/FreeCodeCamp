# freeCodeCamp Data Analysis Projects

Solutions to the freeCodeCamp **Data Analysis with Python** certification projects.

## Projects

| File | Project |
|------|---------|
| [demographic_data_analyzer.py](demographic_data_analyzer.py) | Demographic Data Analyzer |
| [mean_var_std.py](mean_var_std.py) | Mean, Variance and Standard Deviation Calculator |
| [medical_data_visualizer.py](medical_data_visualizer.py) | Medical Data Visualizer |
| [sea_level_predictor.py](sea_level_predictor.py) | Sea Level Predictor |
| [time_series_visualizer.py](time_series_visualizer.py) | Time Series Visualizer |

## Setup

```bash
pip install -r requirements.txt
```

## Usage

Dataset `adult.data.csv` and unit tests (`test_module.py`) are included:

```bash
python -m unittest test_module -v
```

Or call functions directly:

```python
from demographic_data_analyzer import calculate_demographic_data
calculate_demographic_data()
```

## Certification

- [Data Analysis with Python](https://www.freecodecamp.org/learn/data-analysis-with-python/)
