USE proyecto_2;

CREATE USER 'proyecto_2'@'localhost' IDENTIFIED BY 'proyecto_2';

GRANT ALL PRIVILEGES ON proyecto_2.* TO 'proyecto_2'@'localhost';

FLUSH PRIVILEGES;