-- Original table definitions; no schema changes.
CREATE TABLE Artists (
    artist_id INTEGER PRIMARY KEY,
    artist_name TEXT NOT NULL,
    country TEXT
);

CREATE TABLE Customers (
    customer_id INTEGER PRIMARY KEY,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    created_at TEXT NOT NULL
);

CREATE TABLE Genres (
    genre_id INTEGER PRIMARY KEY,
    genre_name TEXT NOT NULL UNIQUE
);

CREATE TABLE Records (
    record_id INTEGER PRIMARY KEY,
    artist_id INTEGER NOT NULL,
    genre_id INTEGER NOT NULL,
    title TEXT NOT NULL,
    release_year INTEGER,
    price NUMERIC NOT NULL,
    stock_quantity INTEGER NOT NULL,

    FOREIGN KEY (artist_id)
        REFERENCES Artists(artist_id),

    FOREIGN KEY (genre_id)
        REFERENCES Genres(genre_id)
);

CREATE TABLE Orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    order_date TEXT NOT NULL,
    order_status TEXT NOT NULL,

    FOREIGN KEY (customer_id)
        REFERENCES Customers(customer_id)
);

CREATE TABLE OrderItems (
    order_item_id INTEGER PRIMARY KEY,
    order_id INTEGER NOT NULL,
    record_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price NUMERIC NOT NULL,

    FOREIGN KEY (order_id)
        REFERENCES Orders(order_id),

    FOREIGN KEY (record_id)
        REFERENCES Records(record_id)
);

CREATE TABLE Payments (
    payment_id INTEGER PRIMARY KEY,
    order_id INTEGER NOT NULL UNIQUE,
    amount NUMERIC NOT NULL,
    payment_date TEXT,
    payment_method TEXT,
    payment_status TEXT NOT NULL,

    FOREIGN KEY (order_id)
        REFERENCES Orders(order_id)
);
