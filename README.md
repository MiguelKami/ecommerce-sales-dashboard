# Ecommerce Sales Analytics Dashboard

## Overview

This project is a sales analytics dashboard built using Python, PostgreSQL, and Streamlit.

The dashboard analyzes ecommerce sales performance and provides interactive insights through charts, KPI metrics, and data tables.

It allows managers, analysts, or business owners to quickly understand revenue trends, product performance, and customer value.

---

## Features

### Metrics
• Total Revenue  
• Total Orders  
• Average Order Value  

### Sales Analytics
• Revenue by Day  
• Orders per Day  

### Product Insights
• Top 5 Products by Revenue  
• Revenue by Category  

### Customer Insights
• Top Customers by Total Spend  

### Interactive Filters
• Date Range Filter  
• Category Selection  

---

## Tech Stack

Python  
PostgreSQL  
Streamlit  
Pandas  
SQL  
python-dotenv

---

## Project Structure

EcommerceDashboard
│
├── app
│ ├── main.py
│ ├── db_connection.py
│ └── queries.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md

---

## Setup Instructions

### 1 Install Dependencies

Install the required Python packages:

pip install -r requirements.txt

---

### 2 Configure Database Connection

Create a `.env` file in the root project folder.

Example configuration:

DB_NAME=ecommerce_dashboard
DB_USER=postgres
DB_PASSWORD=password
DB_HOST=localhost
DB_PORT=5432

---

### 3 Run the Dashboard

Navigate to the application folder

Run the Streamlit application

The dashboard will open automatically in your browser.

---

## Dashboard Sections

### Metrics
Provides a quick summary of business performance including revenue, number of orders, and average order value.

### Revenue by Day
A time series visualization that shows daily sales trends.

### Orders per Day
Displays order volume patterns across time.

### Top Products
Highlights the products generating the highest revenue.

### Category Revenue
Shows how revenue is distributed across product categories.

### Top Customers
Identifies customers contributing the highest total spending.

---

## Business Value

This dashboard helps businesses:

• Monitor sales performance  
• Identify top performing products  
• Understand revenue trends over time  
• Track customer purchasing behavior  
• Make data driven decisions  

---

## Future Improvements

Possible enhancements include:

• Interactive charts using Plotly  
• Customer lifetime value analysis  
• Profit margin tracking  
• Automated data refresh pipelines  
• Deployment using Streamlit Cloud or Docker