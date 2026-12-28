-- ECOMMERCE --

-- CREATE DATABASE ecommerce;
-- SHOW DATABASES;

USE ecommerce;
/*
CREATE TABLE customers(
	cust_id INT(10) PRIMARY KEY AUTO_INCREMENT,
    cust_name VARCHAR(50) NOT NULL,
    gender VARCHAR(10) CHECK (gender IN ('Male','Female')),
    email VARCHAR(20),
    past_records VARCHAR(30)
);
*/
-- DESCRIBE customers;
-- INSERT INTO customers(cust_name,gender,email,past_records) VALUES("David","Male","dav100@gmail.com",6);
-- SELECT * FROM customers

/*
CREATE TABLE orders_ecom(
	order_id INT PRIMARY KEY AUTO_INCREMENT,
    cust_id VARCHAR(50) NOT NULL,
    p_id INT(20) NOT NULL,
    qty DECIMAL(10,2) NOT NULL CHECK (qty<=50),
    order_time timestamp default current_timestamp
);
*/
-- DESCRIBE orders_ecom;
-- INSERT INTO orders_ecom(cust_id,p_id,qty) VALUES(2,4,3);
-- SELECT * FROM orders_ecom
/*
CREATE TABLE products(
	p_id INT(10) PRIMARY KEY AUTO_INCREMENT,
    p_name VARCHAR(50) NOT NULL,
    category VARCHAR(50) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    stock_qty DECIMAL(10,2) NOT NULL
);
*/
-- DESCRIBE products;
-- INSERT INTO products(p_name,category,price,stock_qty) VALUES("NVIDIA 4060","Electronics",38900,5);
-- SELECT * FROM products
