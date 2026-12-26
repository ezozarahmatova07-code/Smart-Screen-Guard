
# Smart Screen Guard

Smart Screen Guard is a Python-based computer activity monitoring and screen protection system.

## Project Overview

The application monitors active desktop applications, tracks usage duration, detects selected game processes, and displays a black-screen protection overlay when a monitored application is detected.

It also collects application usage data for analysis and future machine learning development.

## Features

- Active application detection
- Application usage time tracking
- Game process detection
- Full-screen protection overlay
- Daily monitoring statistics
- CSV data collection
- Data preprocessing
- Feature engineering
- Exploratory Data Analysis (EDA)
- Machine Learning dataset preparation

## Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Psutil
- Tkinter
- PyWin32

## Project Structure

```text
Loyiha/
├── data/
├── models/
├── notebooks/
├── reports/
├── src/
├── tests/
├── dashboard.py
├── monitor.py
├── screen_guard.py
├── stats.json
├── .gitignore
└── README.md
```

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Install dependencies:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn psutil pywin32
```

## Run the Application

```bash
python dashboard.py
```

## Current Development Status

The monitoring, data collection, preprocessing, feature engineering, EDA, and screen protection components have been implemented.

Machine learning model training and full system integration are still in development.

## Privacy

The application records active application names and usage duration. It does not capture screenshots, keystrokes, or personal message content.

## Author

E'zoza Raxmatova