
PRAGMA foreign_keys = ON;

-- 1. Families table
CREATE TABLE families (
    family_id INTEGER PRIMARY KEY AUTOINCREMENT,
    family_name VARCHAR(100) NOT NULL,
    address TEXT,
    phone VARCHAR(15),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- 2. Members table
CREATE TABLE members (
    member_id INTEGER PRIMARY KEY AUTOINCREMENT,
    family_id INTEGER,
    name VARCHAR(100) NOT NULL,
    relationship VARCHAR(30),
    date_of_birth DATE,
    gender VARCHAR(20),
    phone VARCHAR(15),
    email VARCHAR(100),
    is_family_head INTEGER DEFAULT 0,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (family_id)
        REFERENCES families(family_id)
        ON DELETE SET NULL
);

-- 3. User accounts table
CREATE TABLE user_accounts (
    account_id INTEGER PRIMARY KEY AUTOINCREMENT,
    member_id INTEGER NOT NULL UNIQUE,
    username VARCHAR(100) NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    role VARCHAR(20) DEFAULT 'member',
    account_status VARCHAR(20) DEFAULT 'active',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (member_id)
        REFERENCES members(member_id)
        ON DELETE CASCADE,

    CHECK (role IN ('pastor', 'admin', 'member'))
);

-- 4. Family join requests table
CREATE TABLE family_join_requests (
    request_id INTEGER PRIMARY KEY AUTOINCREMENT,
    member_id INTEGER NOT NULL,
    family_id INTEGER NOT NULL,
    status VARCHAR(20) DEFAULT 'pending',
    requested_at DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (member_id)
        REFERENCES members(member_id)
        ON DELETE CASCADE,

    FOREIGN KEY (family_id)
        REFERENCES families(family_id)
        ON DELETE CASCADE,

    CHECK (status IN ('pending', 'approved', 'rejected'))
);
