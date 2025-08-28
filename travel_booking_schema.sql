-- Travel Booking Application schema (MySQL style)

CREATE TABLE auth_user (
    id INT AUTO_INCREMENT PRIMARY KEY,
    password VARCHAR(128) NOT NULL,
    last_login DATETIME NULL,
    is_superuser BOOLEAN NOT NULL,
    username VARCHAR(150) NOT NULL UNIQUE,
    first_name VARCHAR(150) NOT NULL,
    last_name VARCHAR(150) NOT NULL,
    email VARCHAR(254) NOT NULL,
    is_staff BOOLEAN NOT NULL,
    is_active BOOLEAN NOT NULL,
    date_joined DATETIME NOT NULL
);

CREATE TABLE bookings_profile (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL UNIQUE,
    phone VARCHAR(20),
    city VARCHAR(100),
    CONSTRAINT fk_profile_user FOREIGN KEY(user_id) REFERENCES auth_user(id) ON DELETE CASCADE
);

CREATE TABLE bookings_traveloption (
    id INT AUTO_INCREMENT PRIMARY KEY,
    type VARCHAR(10) NOT NULL,
    source VARCHAR(100) NOT NULL,
    destination VARCHAR(100) NOT NULL,
    departure_datetime DATETIME NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    available_seats INT UNSIGNED NOT NULL DEFAULT 0
);

CREATE TABLE bookings_booking (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    travel_option_id INT NOT NULL,
    num_seats INT UNSIGNED NOT NULL,
    total_price DECIMAL(12,2) NOT NULL,
    booking_date DATETIME NOT NULL,
    status VARCHAR(10) NOT NULL DEFAULT 'Confirmed',
    CONSTRAINT fk_booking_user FOREIGN KEY(user_id) REFERENCES auth_user(id) ON DELETE CASCADE,
    CONSTRAINT fk_booking_travel FOREIGN KEY(travel_option_id) REFERENCES bookings_traveloption(id) ON DELETE RESTRICT
);

-- Sample data (as in fixtures/sample_data.json)
INSERT INTO bookings_traveloption (id, type, source, destination, departure_datetime, price, available_seats) VALUES
(1, 'Bus', 'Pune', 'Mumbai', '2025-09-10 09:00:00', 799.00, 30),
(2, 'Train', 'Nashik', 'Pune', '2025-09-12 06:30:00', 499.00, 100),
(3, 'Flight', 'Mumbai', 'Delhi', '2025-09-15 14:15:00', 5499.00, 20);
