-- ================================
-- Digital Gate Pass System Database
-- ================================

-- Users Table
IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='Users' AND xtype='U')
CREATE TABLE Users (
    UserID INT IDENTITY(1,1) PRIMARY KEY,
    Username NVARCHAR(50) NOT NULL UNIQUE,
    Password NVARCHAR(50) NOT NULL,  
    Role NVARCHAR(20) NOT NULL,
    CreatedAt DATETIME DEFAULT GETDATE()
);

-- Visitors Table
IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='Visitors' AND xtype='U')
CREATE TABLE Visitors (
    VisitorID INT IDENTITY(1,1) PRIMARY KEY,
    FullName NVARCHAR(100) NOT NULL,
    CNIC NVARCHAR(20),
    ContactNumber NVARCHAR(20),
    Purpose NVARCHAR(200)
);

-- GatePass Table
IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='GatePass' AND xtype='U')
CREATE TABLE GatePass (
    GatePassID INT IDENTITY(1,1) PRIMARY KEY,
    VisitorID INT NOT NULL,
    IssuedBy INT NOT NULL,
    IssueTime DATETIME DEFAULT GETDATE(),
    ExpiryTime DATETIME,
    Status NVARCHAR(20) DEFAULT 'Active',

    FOREIGN KEY (VisitorID) REFERENCES Visitors(VisitorID),
    FOREIGN KEY (IssuedBy) REFERENCES Users(UserID)
);

-- Security Log Table
IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='SecurityLog' AND xtype='U')
CREATE TABLE SecurityLog (
    LogID INT IDENTITY(1,1) PRIMARY KEY,
    GatePassID INT NOT NULL,
    EntryTime DATETIME DEFAULT GETDATE(),
    ExitTime DATETIME NULL,

    FOREIGN KEY (GatePassID) REFERENCES GatePass(GatePassID)
);

-- Default Admin User
IF NOT EXISTS (SELECT * FROM Users WHERE Username = 'admin')
INSERT INTO Users (Username, Password, Role)
VALUES ('admin', 'admin123', 'Admin');
