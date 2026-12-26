CREATE TABLE IF NOT EXISTS venture_in(
    transaction_date DATE NOT NULL,
    posted_date DATE NOT NULL,
    card_no INT NULL,
    description VARCHAR(255) NULL,
    category VARCHAR(255) NULL,CREATE DATABASE IF NOT EXISTS sb_finance
    DEFAULT CHARACTER SET utf8mb4
    DEFAULT COLLATE utf8mb4_general_ci
);

CREATE TABLE IF NOT EXISTS sb_finance.venture_in(
    transaction_date DATE NOT NULL,
    posted_date DATE NOT NULL,
    card_no INT NULL,
    description VARCHAR(255) NULL,
    category VARCHAR(255) NULL,
    debit DECIMAL(10,2) NULL,
    credit DECIMAL(10,2) NULL
);

CREATE TABLE IF NOT EXISTS sb_finance.savor_in(
    transaction_date DATE NOT NULL,
    posted_date DATE NOT NULL,
    card_no INT NULL,
    description VARCHAR(255) NULL,
    category VARCHAR(255) NULL,
    debit DECIMAL(10,2) NULL,
    credit DECIMAL(10,2) NULL
);

CREATE TABLE IF NOT EXISTS sb_finance.capone_checking_in(
    account SMALLINT NOT NULL,
    vendor VARCHAR(255) NOT NULL,
    transaction_date DATE NOT NULL,
    transaction_type VARCHAR(255) NOT NULL,
    amount DECIMAL(10,2) NOT NULL
);  

CREATE TABLE IF NOT EXISTS sb_finance.checking_in(
    account_number SMALLINT NOT NULL,
    transaction_description VARCHAR(255) NOT NULL,
    transaction_date DATE NOT NULL, 
    transaction_type VARCHAR(255) NOT NULL,
    transaction_amount DECIMAL(10,2) NOT NULL,
    balande DECIMAL(10,2) NOT NULL
);

CREATE TABLE IF NOT EXISTS sb_finance.source(
    id TINYINT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    source_name VARCHAR(255) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS sb_finance.vendor (
    id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    vendor_name  VARCHAR(255) NOT NULL UNIQUE,
    category INT NULL
);

CREATE TABLE IF NOT EXISTS sb_finance.category(
    id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    category_name VARCHAR(255) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS sb_finance.transactions(
    date DATE NOT NULL,
    vendor INT NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    source TINYINT NOT NULL
    debit DECIMAL(10,2) NULL,
    credit DECIMAL(10,2) NULL
);