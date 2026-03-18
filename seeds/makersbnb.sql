-- The job of this file is to reset all of our important database tables.
-- And add any data that is needed for the tests to run.
-- This is so that our tests, and application, are always operating from a fresh
-- database state, and that tests don't interfere with each other.

-- First, we must delete (drop) all our tables
DROP TABLE IF EXISTS bookings;
DROP SEQUENCE IF EXISTS bookings_id_seq; 

DROP TABLE IF EXISTS listings;
DROP SEQUENCE IF EXISTS listings_id_seq; 

DROP TABLE IF EXISTS users;
DROP SEQUENCE IF EXISTS users_id_seq;





-- Then, we recreate them
CREATE SEQUENCE IF NOT EXISTS users_id_seq;
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    first_name text,
    last_name text,
    email varchar(255),
    password varchar(255)
);

CREATE SEQUENCE IF NOT EXISTS listings_id_seq;
CREATE TABLE listings (
    id SERIAL PRIMARY KEY,
    name text,
    description varchar(255),
    price_per_night numeric(10,2),
    available_from date,
    available_to date,
    -- The foreign key name is always {other_table_singular}_id
    user_id int,
    constraint fk_user foreign key(user_id)
        references users(id)
        on delete cascade
);

CREATE SEQUENCE IF NOT EXISTS bookings_id_seq;
CREATE TABLE bookings (
    id SERIAL PRIMARY KEY,
    check_in date,
    check_out date,
    total_price numeric(10,2),
    -- The foreign key name is always {other_table_singular}_id
    user_id int,
    constraint fk_user foreign key(user_id)
<<<<<<< HEAD
    references users(id)
    on delete cascade,
=======
        references users(id)
        on delete cascade,
>>>>>>> bf4f6ee89c2caeda15c6ded0696f5208be80fac8
    -- The foreign key name is always {other_table_singular}_id
    listing_id int, 
    constraint fk_listing foreign key(listing_id)
        references listings(id)
        on delete cascade
);

-- Finally, we add any records that are needed for the tests to run
INSERT INTO users (first_name, last_name, email, password) VALUES ('Sarah', 'Gray', 'sarah@outlook.com', 'sarah123');
INSERT INTO users (first_name, last_name, email, password) VALUES ('Liyana', 'Ali', 'liyanakm@hotmail.com', 'liyana9876');
INSERT INTO users (first_name, last_name, email, password) VALUES ('John', 'Cena', 'therealjohncena@gmail.com', 'youcantseeme');

INSERT INTO listings (name, description, price_per_night, available_from, available_to, user_id) VALUES ('35 Windsor Avenue', 'Nice house next to beach', 110.25, '2026-03-16', '2026-03-26', 1);
INSERT INTO listings (name, description, price_per_night, available_from, available_to, user_id) VALUES ('45 Buckingham Palace', 'Large house in the city', 120, '2026-03-16', '2026-03-26', 2);
INSERT INTO listings (name, description, price_per_night, available_from, available_to, user_id) VALUES ('21 Carnaby Way', 'Small windowless house', 12.25, '2026-04-01', '2026-05-02', 3);

INSERT INTO bookings (check_in, check_out, total_price, user_id, listing_id) VALUES ('2026-03-16', '2026-03-26', 1200, 3, 2);