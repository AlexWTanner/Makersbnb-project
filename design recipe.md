# Two Tables Design Recipe Template

_Copy this recipe template to design and create two related database tables from a specification._

## 1. Extract nouns from the user stories or specification

```
# SIGNUP USER STORY:
#  As a user i want to create a account so i can use the website to book or list spaces.

THE USER CAN ACCESS A SIGNUP PAGE
THE USER CAN ENTER THEIR EMAIL AND PASSWORD


#LOGIN USER STORY:
# As a user i want to login to my account so that i can access the platform.
As a user I want to create a space (for listing)
As a user I need an email address to confirm bookings






```

```
Nouns:

users, 
```
id
name
email
password
```
Nouns:

listing, 
```
id
user_id
description
name
price_per_night
available_from
available_to
```

Nouns:

bookings,
```
user_id
check_in
check_out
total_price
listing_id





## 2. Infer the Table Name and Columns

Put the different nouns in this table. Replace the example with your own nouns.

| Record                | Properties                                                                    |
| --------------------- | ------------------------------------------------------------------------------|
| users                 | id, name, email, password                                                     |
| listings              | id, name, description, user_id, price_per_night, available_from, available_to |
| bookings              | user_id, check_in, check_out, total_price, listing_id                         |   

1. Name of the first table (always plural): `users` 

    Column names: id, name, email, password 

2. Name of the second table (always plural): `listings` 

    Column names: id, `name`, description, user_id, price_per_night, available_from, available_to

3. Name of the third table (always plural): `bookings`

    Column names: user_id, check_in, check_out, total_price, listing_id 

## 3. Decide the column types

[Here's a full documentation of PostgreSQL data types](https://www.postgresql.org/docs/current/datatype.html).

Most of the time, you'll need either `text`, `int`, `bigint`, `numeric`, or `boolean`. If you're in doubt, do some research or ask your peers.

Remember to **always** have the primary key `id` as a first column. Its type will always be `SERIAL`.

```
# EXAMPLE:

Table: users
id: SERIAL
name: text
email: varchar(255)
password: varchar(16)

Table: listings 
id: SERIAL
name: text
description: varchar(255)
user_id: int
price_per_night: varchar(255)
available_from: date
available_to: date

Table: bookings
id: SERIAL
user_id: int
check_in: date
check_out: date
total_price: varchar(255)
listing_id: int
```

## 4. Decide on The Tables Relationship

Most of the time, you'll be using a **one-to-many** relationship, and will need a **foreign key** on one of the two tables.

To decide on which one, answer these two questions:

1. Can one [Users] have many [listings]? (Yes/)
2. Can one [Listings] have many [Users]? (No)
3. Can one [Listings] have many [Bookings]? (no)

You'll then be able to say that:

1. **[A] has many [B]**
2. And on the other side, **[B] belongs to [A]**
3. In that case, the foreign key is in the table [B]

Replace the relevant bits in this example with your own:

```
#
```

*If you can answer YES to the two questions, you'll probably have to implement a Many-to-Many relationship, which is more complex and needs a third table (called a join table).*

## 5. Write the SQL

```sql
-- EXAMPLE
-- file: albums_table.sql

-- Replace the table name, columm names and types.

-- Create the table without the foreign key first.
CREATE TABLE users (
  id SERIAL PRIMARY KEY,
  name text,
  email varchar(255),
  password varchar(16)
);

-- Then the table with the foreign key second.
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

CREATE TABLE bookings (
id SERIAL PRIMARY KEY,
check_in date,
check_out date,
total_price numeric(10,2),
-- The foreign key name is always {other_table_singular}_id
user_id int,
  constraint fk_user foreign key(user_id)
    references users(id)
    on delete cascade,
-- The foreign key name is always {other_table_singular}_id
listing_id int, 
  constraint fk_listing foreign key(listing_id)
    references listings(id)
    on delete cascade
);
```

## 6. Create the tables

```bash
psql -h 127.0.0.1 database_name < makersbnb_table.sql
```