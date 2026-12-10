USE proyecto_2;

CREATE TABLE geos(
    id INT AUTO_INCREMENT PRIMARY,
    lat DECIMAL(10, 4) NOT NULL,
    lon DECIMAL(10, 4) NOT NULL,

    CONSTRAINT pk_geos PRIMARY KEY(id)
)

CREATE TABLE sddresses(
    id INT AUTO_INCREMENT,
    street VARCHAR(50) NOT NULL,
    suite VARCHAR(25) NOT NULL,
    city VARCHAR(50) NOT NULL,
    zipcode VARCHAR(20) NOT NULL,
    geo INT NOT NULL,

    CONSTRAINT pk_addresses PRIMARY KEY(id),
    CONSTRAINT fk_addresses_geo FOREIGN KEY(geo) REFERENCES geos(id)
)

CREATE TABLE companies(
    id INTEGER AUTO_INCREMENT,
    name VARCHAR(50) NOT NULL,
    catchPhrase VARCHAR(255) NOT NULL,
    bs TEXT NOT NULL,

    CONSTRAINT pk_companies PRIMARY KEY (id)
) 

CREATE TABLE users(
    id INTEGER AUTO_INCREMENT,
    name VARCHAR(50) NOT NULL,
    username VARCHAR(25) NOT NULL,
    email VARCHAR(255) NOT NULL,
    address INTEGER NOT NULL,
    phone VARCHAR(15) NOT NULL,
    website VARCHAR(2048) NOT NULL,
    company INTEGER NOT NULL,

    CONSTRAINT pk_users PRIMARY KEY (id),
    CONSTRAINT fk_users_addresses FOREIGN KEY (address) REFERENCES addresses(id),
    CONSTRAINT fk_users_companies FOREIGN KEY (company) REFERENCES companies(id)
) 

CREATE TABLE posts(
    id INTEGER AUTO_INCREMENT,
    title VARCHAR(50) NOT NULL,
    body TEXT NOT NULL,
    userId INTEGER NOT NULL,

    CONSTRAINT pk_posts PRIMARY KEY (id),
    CONSTRAINT fk_posts_users FOREIGN KEY (userId) REFERENCES users(id)
) 

CREATE TABLE comments(
    id INTEGER AUTO_INCREMENT,
    name VARCHAR(50) NOT NULL,
    email VARCHAR(255) NOT NULL,
    body TEXT NOT NULL,
    postId INTEGER NOT NULL,

    CONSTRAINT pk_comments PRIMARY KEY (id),
    CONSTRAINT fk_comments_posts FOREIGN KEY (postId) REFERENCES posts(id)
) 

CREATE TABLE albums(
    id INTEGER AUTO_INCREMENT,
    title VARCHAR(50) NOT NULL,
    userId INTEGER NOT NULL,

    CONSTRAINT pk_albums PRIMARY KEY (id),
    CONSTRAINT fk_albums_users FOREIGN KEY (userId) REFERENCES users(id)
) 

CREATE TABLE photos(
    id INTEGER AUTO_INCREMENT,
    title VARCHAR(50) NOT NULL,
    url VARCHAR(2048) NOT NULL,
    thumbnailUrl VARCHAR(2048) NOT NULL,
    albumId INTEGER NOT NULL,

    CONSTRAINT pk_photos PRIMARY KEY (id),
    CONSTRAINT fk_photos_albums FOREIGN KEY (albumId) REFERENCES albums(id)
) 

CREATE TABLE todos(
    id INTEGER AUTO_INCREMENT,
    title VARCHAR(50) NOT NULL,
    completed TINYINT NOT NULL,

    CONSTRAINT pk_todos PRIMARY KEY (id)
)