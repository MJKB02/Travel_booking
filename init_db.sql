CREATE DATABASE IF NOT EXISTS travel_booking;
CREATE USER IF NOT EXISTS 'django_user'@'localhost' IDENTIFIED BY 'StrongPassword123!';
GRANT ALL PRIVILEGES ON travel_booking.* TO 'django_user'@'localhost';
FLUSH PRIVILEGES;
