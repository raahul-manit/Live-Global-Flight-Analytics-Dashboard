# ✈️ Live Global Flight Analytics Dashboard

A dynamic and interactive **Power BI dashboard** designed to analyze global aircraft activity using real-time aviation data.  
This project builds a simple **data pipeline using Python** to collect flight data and visualize it through a **Power BI dashboard**.

---
<img width="1276" height="719" alt="dashboard" src="https://github.com/user-attachments/assets/a9770d5f-79ec-486f-a7bf-81182253dd28" />



## Short Description / Purpose

The **Live Global Flight Analytics Dashboard** uses real-time aircraft data from the **OpenSky Network API** to provide insights into global air traffic activity.

It helps analyze:

- Aircraft distribution across countries
- Flight speed patterns
- Altitude distribution of aircraft
- Aircraft status (airborne vs on ground)

This project demonstrates a **data pipeline + analytics dashboard workflow** commonly used in real data analyst projects.

---

## Dashboard Preview

*(Add your Power BI dashboard screenshot here after uploading your repo)*

Example:

![Flight Dashboard](dashboard_preview.png)

---

## Tech Stack

The project was built using the following tools and technologies:

- 🐍 **Python** – Data ingestion and pipeline development  
- 📊 **Power BI Desktop** – Data visualization and dashboard creation  
- 📂 **Pandas** – Data cleaning and transformation  
- 🌐 **OpenSky Network API** – Real-time aviation data source  
- 📝 **DAX (Data Analysis Expressions)** – Calculated measures in Power BI  
- 📁 **CSV Files** – Data storage format  
- 🧠 **Data Modeling** – Structured dataset for analytical reporting  

---

## Data Source

- **Source:** OpenSky Network API  
- **Description:** Real-time aircraft state vector data including:

  - Aircraft ICAO identifier
  - Callsign
  - Origin country
  - Latitude & Longitude
  - Velocity
  - Altitude
  - Aircraft status

The API provides global flight activity data used to build analytics insights.

---

## Features / Highlights

### Business Problem

Global aviation produces massive amounts of flight data, but understanding patterns in aircraft movement and activity is difficult without proper visualization.

Questions that analysts might ask include:

- Which countries currently have the most aircraft activity?
- What are the typical speeds of aircraft?
- How many aircraft are airborne vs on the ground?
- What altitude ranges dominate global air traffic?

This dashboard helps answer these questions through data visualization.

---

### Goal of the Dashboard

The objective of this project is to:

- Build a **data pipeline that collects flight data**
- Clean and prepare the dataset for analysis
- Create an **interactive Power BI dashboard**
- Visualize global flight activity and patterns

---

## Walkthrough of Key Visuals

### Global Flight Map
Displays aircraft positions worldwide using **latitude and longitude coordinates**.

Each bubble represents an aircraft currently captured in the dataset.

---

### Total Flights KPI
Displays the total number of aircraft detected in the dataset.

This provides a quick overview of current global flight activity.

---

### Flights by Origin Country
A bar chart showing aircraft distribution by origin country.

This helps identify regions with the highest aviation activity.

---

### Flight Status Distribution
A pie chart showing aircraft status:

- Airborne
- On Ground

---

### Speed Category Distribution
Aircraft speeds are categorized into:

- Low speed
- Medium speed
- High speed
- Very high speed

This helps analyze aircraft operational speed ranges.

---

### Altitude Category Analysis
Aircraft are grouped into altitude ranges to understand vertical distribution in airspace.

---

## Data Pipeline Architecture

The project uses a simple **Python-based data pipeline**:

```
OpenSky API
      ↓
Python Data Collection
      ↓
Raw CSV Storage
      ↓
Data Cleaning (Pandas)
      ↓
Feature Engineering
      ↓
Analysis Dataset
      ↓
Power BI Dashboard
```

---

## Project Structure

```
flight_pipeline_project
│
├── data
│   ├── raw
│   │   └── flights_raw_timestamp.csv
│   │
│   └── cleaned
│       ├── flights_cleaned.csv
│       └── flights_analysis.csv
│
├── scripts
│   ├── clean_data.py
│   └── prepare_analysis_data.py
│
├── dashboard
│   └── flight_dashboard.pbix
│
├── logs
│
├── main.py
├── requirements.txt
└── README.md
```

---

## How to Run the Project

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Collect Flight Data

```bash
python main.py
```

### Clean the Data

```bash
python scripts/clean_data.py
```

### Prepare Analysis Dataset

```bash
python scripts/prepare_analysis_data.py
```

After this, open the **Power BI dashboard file** inside the `dashboard` folder.

---

## Future Improvements

Possible improvements for this project include:

- Automating the pipeline using **Task Scheduler / Airflow**
- Storing data in a **SQL database**
- Performing **historical trend analysis**
- Deploying the dashboard using **Power BI Service**
- Building a **real-time streaming pipeline**

