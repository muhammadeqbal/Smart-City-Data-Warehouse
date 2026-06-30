# Smart City Data Warehouse 🚦🏙️

A comprehensive **Smart City Data Warehouse** project designed to collect, integrate, store, and analyze urban traffic data for decision-making and business intelligence purposes.

The project demonstrates the complete data warehousing process, including data modeling, ETL concepts, analytical SQL queries, and an interactive dashboard built with Python.

---

# Project Overview

Modern smart cities generate massive amounts of data every day. This project aims to organize and analyze traffic-related information using a **Data Warehouse** architecture.

The warehouse enables city administrators and analysts to answer important analytical questions such as:

* Which areas experience the highest traffic volume?
* How does traffic change over time?
* What are the busiest locations?
* What trends can be observed across different years?

---

# Features

* Star Schema Data Warehouse Design
* Fact and Dimension Tables
* Traffic Data Analysis
* SQL Analytical Queries
* Interactive Dashboard
* Data Visualization
* Business Intelligence Reports
* Scalable Database Structure

---

# Technologies Used

* Python
* MySQL
* SQLAlchemy
* Pandas
* Streamlit
* Plotly
* Matplotlib
* NumPy

---

# Database Schema

The warehouse follows a **Star Schema** architecture.

### Fact Table

* Fact_Traffic

### Dimension Tables

* Dim_Time
* Dim_Location
* Dim_Vehicle
* Dim_Weather

---

# Dashboard

The dashboard provides interactive visualizations including:

* Traffic Volume by Area
* Traffic Trends by Year
* Vehicle Distribution
* Weather Impact Analysis
* Interactive Charts
* Business Intelligence Reports

---

# Project Structure

```
Smart-City-Data-Warehouse/
│
├── dashboard/
│   ├── app.py
│   ├── charts.py
│   └── pages/
│
├── database/
│   ├── schema.sql
│   ├── sample_data.sql
│   └── queries.sql
│
├── data_generator/
│   ├── traffic_generator.py
│   └── weather_generator.py
│
├── images/
│   ├── dashboard.png
│   ├── star_schema.png
│   └── er_diagram.png
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Installation

Clone the repository:

```bash
git clone https://github.com/your-username/Smart-City-Data-Warehouse.git
```

Move into the project directory:

```bash
cd Smart-City-Data-Warehouse
```

Install the required packages:

```bash
pip install -r requirements.txt
```

---

# Run the Dashboard

```bash
streamlit run app.py
```

---

# Example Analytical Queries

Example analyses include:

* Total traffic volume by area
* Yearly traffic statistics
* Vehicle category analysis
* Weather-based traffic comparison
* Peak traffic locations

---

# Future Improvements

* Real-time traffic data integration
* IoT sensor support
* Machine Learning traffic prediction
* Traffic congestion forecasting
* Interactive GIS maps
* REST API integration
* Cloud deployment
* Automated ETL pipelines

---

# Screenshots

Add screenshots of your dashboard here.

Example:

```
images/dashboard.png
images/star_schema.png
images/er_diagram.png
```

---

# Learning Objectives

This project was developed to practice and demonstrate knowledge in:

* Data Warehouse Design
* Star Schema Modeling
* Dimensional Modeling
* SQL Analytics
* Data Visualization
* Dashboard Development
* Business Intelligence
* Python Data Analysis

---

# Author

**Muhammad Eqbal Rezaie**

---

# License

This project is licensed under the MIT License.

Feel free to use, modify, and improve this project for educational and research purposes.
