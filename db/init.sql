CREATE TABLE IF NOT EXISTS users (
    user_pk INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    created_at INT NOT NULL
);

CREATE TABLE IF NOT EXISTS destinations (
    destination_pk INT AUTO_INCREMENT PRIMARY KEY,
    user_fk INT NOT NULL,
    title VARCHAR(255) NOT NULL,
    date_from DATE NOT NULL,
    date_to DATE NOT NULL,
    description TEXT,
    location VARCHAR(255),
    country VARCHAR(255),
    created_at INT NOT NULL,
    FOREIGN KEY (user_fk) REFERENCES users(user_pk)
);
