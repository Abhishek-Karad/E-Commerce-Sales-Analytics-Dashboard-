CREATE DATABASE PROJECT1;
USE PROJECT1;


CREATE TABLE users (
    user_id VARCHAR(20) PRIMARY KEY
);

CREATE TABLE products (
    product_id VARCHAR(50) PRIMARY KEY,
    category VARCHAR(50),
    price DECIMAL(10,2)
);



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

SELECT SUM(final_price) AS total_revenue
FROM transactions;


DROP TABLE ecommerce_raw;

CREATE TABLE ecommerce_raw (
    user_id VARCHAR(20),
    product_id VARCHAR(50),
    category VARCHAR(50),
    price DECIMAL(10,2),
    discount_percent INT,
    final_price DECIMAL(10,2),
    payment_method VARCHAR(50),
    purchase_date_str VARCHAR(20)
);


ALTER TABLE ecommerce_dataset_updated 
RENAME COLUMN `User_ID` TO user_id;

ALTER TABLE ecommerce_dataset_updated 
RENAME COLUMN `Product_ID` TO product_id;

ALTER TABLE ecommerce_dataset_updated 
RENAME COLUMN `Category` TO category;

ALTER TABLE ecommerce_dataset_updated 
RENAME COLUMN `Price (Rs.)` TO price;

ALTER TABLE ecommerce_dataset_updated 
RENAME COLUMN `Discount (%)` TO discount_percent;

ALTER TABLE ecommerce_dataset_updated 
RENAME COLUMN `Final_Price(Rs.)` TO final_price;

ALTER TABLE ecommerce_dataset_updated 
RENAME COLUMN `Payment_Method` TO payment_method;

ALTER TABLE ecommerce_dataset_updated 
RENAME COLUMN `Purchase_Date` TO purchase_date_str;

DESCRIBE ecommerce_dataset_updated;

SELECT purchase_date
FROM ecommerce_dataset_updated
LIMIT 5;

INSERT INTO users (user_id)
SELECT DISTINCT user_id
FROM ecommerce_dataset_updated;
SELECT COUNT(*) FROM users;

SHOW COLUMNS FROM ecommerce_dataset_updated;

INSERT INTO products (product_id, category, price)
SELECT DISTINCT product_id, category, price
FROM ecommerce_dataset_updated;

SELECT purchase_date_str
FROM ecommerce_dataset_updated
LIMIT 5;

INSERT INTO transactions (
    user_id,
    product_id,
    discount_percent,
    final_price,
    payment_method,
    purchase_date
)
SELECT 
    user_id,
    product_id,
    discount_percent,
    final_price,
    payment_method,
    STR_TO_DATE(purchase_date_str, '%d-%m-%Y')  -- we adjust this format
FROM ecommerce_dataset_updated;

SELECT MIN(purchase_date), MAX(purchase_date)
FROM transactions;

CREATE INDEX idx_user ON transactions(user_id);
CREATE INDEX idx_product ON transactions(product_id);
CREATE INDEX idx_date ON transactions(purchase_date);



CREATE VIEW monthly_revenue AS
SELECT 
    DATE_FORMAT(purchase_date, '%Y-%m') AS month,
    SUM(final_price) AS revenue
FROM transactions
GROUP BY month
ORDER BY month;

SELECT * FROM monthly_revenue;

CREATE VIEW category_performance AS
SELECT 
    p.category,
    COUNT(*) AS total_orders,
    SUM(t.final_price) AS revenue
FROM transactions t
JOIN products p ON t.product_id = p.product_id
GROUP BY p.category
ORDER BY revenue DESC;


SELECT * FROM category_performance;

CREATE VIEW customer_clv AS
SELECT 
    user_id,
    COUNT(*) AS total_orders,
    SUM(final_price) AS lifetime_value,
    AVG(final_price) AS avg_order_value
FROM transactions
GROUP BY user_id
ORDER BY lifetime_value DESC;

CREATE VIEW repeat_customers AS
SELECT 
    user_id,
    COUNT(*) AS order_count
FROM transactions
GROUP BY user_id
HAVING order_count > 1;