# E-Commerce Analytics Dashboard

## Project Overview

The **E-Commerce Analytics Dashboard** is a data analytics and business intelligence project designed to analyze customer purchases, revenue trends, product category performance, and customer lifetime value for an online retail platform.

The project integrates **MySQL** for database management and data transformation with **Streamlit** and **Plotly** for interactive dashboard development and visualization.

The dashboard provides business insights related to revenue generation, customer behavior, product performance, and purchasing trends.

---

## Project Demo

Video Demonstration:


https://github.com/user-attachments/assets/cd54b703-3e74-4025-a026-4ecace6fd517





---

## Objectives

- Analyze overall business revenue
- Monitor monthly revenue trends
- Evaluate category-wise sales performance
- Identify top customers based on lifetime value
- Understand customer purchasing behavior
- Build an interactive analytics dashboard using Python
- Optimize data retrieval using SQL indexing and views

---

## Tech Stack

| Technology | Purpose |
|---|---|
| MySQL | Database Management |
| SQL | Data Cleaning & Analytics |
| Python | Backend Development |
| Streamlit | Dashboard Application |
| Plotly | Interactive Data Visualization |
| Pandas | Data Processing |
| SQLAlchemy | Database Connectivity |

---

## Dashboard Features

### KPI Metrics

The dashboard displays important business metrics including:

- Total Revenue
- Average Monthly Revenue
- Active Months
- Top Customers

---

### Interactive Visualizations

The dashboard includes:

- Monthly Revenue Trend Analysis
- Category-wise Revenue Performance
- Customer Lifetime Value (CLV) Analysis
- Revenue Distribution Insights

---

### Modern UI Design

The application includes:

- Responsive layout
- Professional dashboard styling
- Interactive charts using Plotly
- Real-time database integration
- Optimized visual presentation

---

## Database Design

The project uses a structured relational database containing the following tables:

- `users`
- `products`
- `transactions`

Additional SQL views were created for analytical reporting:

- `monthly_revenue`
- `category_performance`
- `customer_clv`
- `repeat_customers`

The SQL workflow includes:

- Data cleaning and transformation
- Column normalization
- Relational schema design
- Index optimization
- Analytical view creation

SQL scripts used in this project include schema creation, data insertion, indexing, and analytical queries.

---

## Key Insights

### Revenue Insights

- The platform generated significant cumulative revenue across all transactions
- Monthly revenue trends help identify seasonal purchasing behavior
- Revenue consistency indicates stable customer engagement

---

### Category Performance

- Certain product categories contributed disproportionately to total revenue
- High-performing categories can be prioritized for inventory and marketing strategies
- Category-based analysis supports product optimization decisions

---

### Customer Insights

- Customer Lifetime Value (CLV) analysis identified high-value customers
- Repeat customers contributed substantially to overall business revenue
- Average order value provides insight into customer purchasing patterns

---

### Business Intelligence Insights

- SQL indexing improved query performance for analytical operations
- Database views simplified complex reporting workflows
- Interactive dashboards enabled faster business decision-making

---

## Database Schema

### Users Table

```sql
CREATE TABLE users (
    user_id VARCHAR(20) PRIMARY KEY
);
```

### Products Table

```sql
CREATE TABLE products (
    product_id VARCHAR(50) PRIMARY KEY,
    category VARCHAR(50),
    price DECIMAL(10,2)
);
```

### Transactions Table

```sql
CREATE TABLE transactions (
    transaction_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id VARCHAR(20),
    product_id VARCHAR(50),
    discount_percent INT,
    final_price DECIMAL(10,2),
    payment_method VARCHAR(50),
    purchase_date DATE,
    
    FOREIGN KEY (user_id) REFERENCES users(user_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);
```

---

## Sample SQL Queries

### Total Revenue

```sql
SELECT SUM(final_price) AS total_revenue
FROM transactions;
```

### Monthly Revenue View

```sql
CREATE VIEW monthly_revenue AS
SELECT 
    DATE_FORMAT(purchase_date, '%Y-%m') AS month,
    SUM(final_price) AS revenue
FROM transactions
GROUP BY month
ORDER BY month;
```

### Customer Lifetime Value

```sql
CREATE VIEW customer_clv AS
SELECT 
    user_id,
    COUNT(*) AS total_orders,
    SUM(final_price) AS lifetime_value,
    AVG(final_price) AS avg_order_value
FROM transactions
GROUP BY user_id
ORDER BY lifetime_value DESC;
```

---

## Dashboard Functionalities

The Streamlit dashboard includes:

- Database connectivity using SQLAlchemy
- Cached query optimization
- Interactive revenue trend charts
- Category performance visualization
- Customer analytics table
- Real-time analytical reporting

---

## Learning Outcomes

Through this project, the following skills were developed:

- Relational Database Design
- SQL Query Optimization
- Streamlit Application Development
- Interactive Dashboard Design
- Business Intelligence Reporting
- Data Visualization using Plotly
- Customer Analytics
- Revenue Trend Analysis

---

## Future Improvements

Potential future enhancements include:

- Real-time transaction streaming
- Predictive sales forecasting
- Customer segmentation using Machine Learning
- Advanced recommendation systems
- Inventory optimization analytics
- Multi-dashboard reporting system

---

## Conclusion

This project demonstrates how SQL, Python, and business intelligence tools can be combined to build a scalable and interactive analytics solution for e-commerce businesses.

The dashboard enables effective monitoring of revenue performance, customer behavior, and product analytics while supporting data-driven business decisions through clean visualization and optimized database architecture.
