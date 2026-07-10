CREATE DATABASE book_exchange;

USE book_exchange;

CREATE TABLE users(
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100),
    password VARCHAR(100)
);

CREATE TABLE books(
    id INT AUTO_INCREMENT PRIMARY KEY,
    book_name VARCHAR(100),
    department VARCHAR(50),
    price INT,
    seller VARCHAR(100)
);


