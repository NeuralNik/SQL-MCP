-- ============================================
-- SQL Query Executor MCP Server
-- Database Setup Script
-- ============================================
-- This script creates the company_db database
-- and populates it with sample employee data.
-- ============================================

-- Create database
CREATE DATABASE IF NOT EXISTS company_db;
USE company_db;

-- Create employees table
DROP TABLE IF EXISTS employees;

CREATE TABLE employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    department VARCHAR(100) NOT NULL,
    salary DECIMAL(10, 2) NOT NULL
);

-- Insert sample data
INSERT INTO employees (name, department, salary) VALUES
    ('Alice Johnson',   'Engineering',      95000.00),
    ('Bob Smith',       'Marketing',        72000.00),
    ('Charlie Brown',   'Engineering',      88000.00),
    ('Diana Prince',    'Human Resources',  67000.00),
    ('Ethan Hunt',      'Operations',       78000.00),
    ('Fiona Gallagher', 'Marketing',        69000.00),
    ('George Lucas',    'Engineering',      102000.00),
    ('Hannah Montana',  'Human Resources',  71000.00),
    ('Ivan Drago',      'Operations',       74000.00),
    ('Julia Roberts',   'Engineering',      97000.00);

-- Verify data
SELECT COUNT(*) AS total_employees FROM employees;
SELECT * FROM employees;
