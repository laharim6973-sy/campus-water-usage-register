
# Campus Water Usage Register 💧

## Project Overview

Campus Water Usage Register is a Python-based application developed to monitor and manage water consumption across different campus buildings.

Facilities staff can enter water meter readings at regular intervals. The application calculates water usage by comparing successive readings and identifies unusually high consumption using predefined limits.

## Objectives

- Record water meter readings.
- Calculate water consumption between successive readings.
- Identify unusually high water usage.
- Maintain reading history with date and time.
- Display water usage information through a dashboard.

## Features

- Add new meter readings through a Streamlit interface.
- Validate readings to prevent decreasing meter values.
- Store readings permanently using CSV files.
- Calculate water consumption automatically.
- Apply different usage limits to different buildings.
- Generate high usage alerts.
- Filter records by building and date.
- Display reading history and charts.

## Buildings and Usage Limits

| Building | Meter ID | Usage Limit |
|---|---|---:|
| Academic Block | M101 | 300 litres |
| Central Library | M102 | 200 litres |
| Boys Hostel | M103 | 500 litres |

## Technologies Used

- Python
- Streamlit
- Pandas
- CSV
- Git and GitHub
- Visual Studio Code

## Project Structure

```text
campus-water-usage-register/
│
├── main.py
├── app.py
├── building.py
├── meter.py
├── usage.py
├── storage.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── data/
    └── .gitkeep
```

## Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/laharim6973-sy/campus-water-usage-register.git
```

### 2. Navigate to the project folder

```bash
cd campus-water-usage-register
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

For Git Bash on Windows:

```bash
source .venv/Scripts/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

## How It Works

1. Facilities staff select a building's meter.
2. They enter the latest meter reading.
3. The application validates the new reading.
4. Water consumption is calculated using the difference between successive readings.
5. The calculated usage is compared with the building's preset limit.
6. High usage is flagged on the dashboard.
7. Reading records are stored in a CSV file.

## Team Project

**Project Title:** Campus Water Usage Register

**Developed using:** Python

**Repository:** https://github.com/laharim6973-sy/campus-water-usage-register
