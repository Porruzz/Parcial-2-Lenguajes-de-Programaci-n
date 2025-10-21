CREATE TABLE orders ( id INT PRIMARY KEY, total INT );
CREATE INDEX idx_orders_total ON orders ( total );
DROP INDEX idx_orders_total;
DROP TABLE orders;
