CREATE TABLE users ( id INT PRIMARY KEY, name TEXT NOT NULL );
INSERT INTO users (id, name) VALUES (1, 'Ana');
SELECT id, name FROM users WHERE id >= 1 ORDER BY name ASC LIMIT 10;
