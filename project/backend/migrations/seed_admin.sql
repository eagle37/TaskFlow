-- Run this AFTER schema.sql to seed a default admin user
-- Default credentials: admin@taskflow.com / admin123
-- password_hash below is bcrypt hash of 'admin123' with 12 rounds

USE taskflow_db;

INSERT INTO users (username, email, password_hash, role)
VALUES (
    'admin',
    'admin@taskflow.com',
    '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj/o3kVqWBZa',
    'admin'
) ON DUPLICATE KEY UPDATE role = 'admin';
