CREATE DATABASE IF NOT EXISTS role_auth_db;

USE role_auth_db;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) UNIQUE,
    password VARCHAR(200),
    role ENUM('admin', 'super_admin'),
    name VARCHAR(100),
    age INT,
    mobile VARCHAR(15),
    email VARCHAR(100),
    city VARCHAR(100)
);
