-- Sample queries for Mini SQL Engine

SELECT * FROM employees;
SELECT name, salary FROM employees WHERE salary > 60000;
SELECT COUNT(*) FROM employees;
SELECT name, department FROM employees WHERE department = 'IT';
SELECT name, salary FROM employees WHERE salary > 50000 AND department = 'HR';
SELECT department, COUNT(*) FROM employees GROUP BY department;

