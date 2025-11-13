"""
Create a sample Chinook database for testing the dashboard.
"""

import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'Chinook.db')

def create_chinook_database():
    """Create a sample Chinook database with test data."""
    
    # Remove existing database
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    print("Creating Chinook database...")
    
    # Create tables
    cursor.execute('''
    CREATE TABLE Genre (
        GenreId INTEGER PRIMARY KEY,
        Name TEXT
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE MediaType (
        MediaTypeId INTEGER PRIMARY KEY,
        Name TEXT
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE Track (
        TrackId INTEGER PRIMARY KEY,
        Name TEXT,
        GenreId INTEGER,
        MediaTypeId INTEGER,
        Milliseconds INTEGER,
        FOREIGN KEY(GenreId) REFERENCES Genre(GenreId),
        FOREIGN KEY(MediaTypeId) REFERENCES MediaType(MediaTypeId)
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE Playlist (
        PlaylistId INTEGER PRIMARY KEY,
        Name TEXT
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE PlaylistTrack (
        PlaylistId INTEGER,
        TrackId INTEGER,
        PRIMARY KEY(PlaylistId, TrackId),
        FOREIGN KEY(PlaylistId) REFERENCES Playlist(PlaylistId),
        FOREIGN KEY(TrackId) REFERENCES Track(TrackId)
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE Customer (
        CustomerId INTEGER PRIMARY KEY,
        FirstName TEXT,
        LastName TEXT,
        BillingCountry TEXT,
        SupportRepId INTEGER
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE Employee (
        EmployeeId INTEGER PRIMARY KEY,
        FirstName TEXT,
        LastName TEXT
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE Invoice (
        InvoiceId INTEGER PRIMARY KEY,
        CustomerId INTEGER,
        InvoiceDate TEXT,
        BillingCountry TEXT,
        Total REAL,
        FOREIGN KEY(CustomerId) REFERENCES Customer(CustomerId)
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE InvoiceLine (
        InvoiceLineId INTEGER PRIMARY KEY,
        InvoiceId INTEGER,
        TrackId INTEGER,
        Quantity INTEGER,
        FOREIGN KEY(InvoiceId) REFERENCES Invoice(InvoiceId),
        FOREIGN KEY(TrackId) REFERENCES Track(TrackId)
    )
    ''')
    
    # Insert test data
    print("Inserting test data...")
    
    # Genres
    genres = [
        (1, 'Rock'),
        (2, 'Jazz'),
        (3, 'Metal'),
        (4, 'Latin'),
        (5, 'Classical'),
    ]
    cursor.executemany('INSERT INTO Genre VALUES (?, ?)', genres)
    
    # Media Types
    media_types = [
        (1, 'MPEG audio file'),
        (2, 'Protected AAC audio file'),
        (3, 'Protected MPEG-4 video file'),
    ]
    cursor.executemany('INSERT INTO MediaType VALUES (?, ?)', media_types)
    
    # Tracks
    tracks = [
        (1, 'Song A', 1, 1, 300000),
        (2, 'Song B', 1, 1, 320000),
        (3, 'Song C', 2, 1, 280000),
        (4, 'Song D', 3, 1, 350000),
        (5, 'Song E', 2, 1, 290000),
        (6, 'Song F', 4, 1, 310000),
        (7, 'Song G', 5, 1, 400000),
        (8, 'Song H', 1, 1, 330000),
        (9, 'Song I', 3, 1, 360000),
        (10, 'Song J', 4, 1, 305000),
    ]
    cursor.executemany('INSERT INTO Track VALUES (?, ?, ?, ?, ?)', tracks)
    
    # Playlists
    playlists = [
        (1, 'Rock Playlist'),
        (2, 'Jazz Playlist'),
        (3, 'Metal Playlist'),
    ]
    cursor.executemany('INSERT INTO Playlist VALUES (?, ?)', playlists)
    
    # Playlist Tracks
    playlist_tracks = [
        (1, 1), (1, 2), (1, 8),
        (2, 3), (2, 5), (2, 10),
        (3, 4), (3, 9),
    ]
    cursor.executemany('INSERT INTO PlaylistTrack VALUES (?, ?)', playlist_tracks)
    
    # Employees
    employees = [
        (1, 'Nancy', 'Edwards'),
        (2, 'Andrew', 'Adams'),
        (3, 'Jane', 'Peacock'),
    ]
    cursor.executemany('INSERT INTO Employee VALUES (?, ?, ?)', employees)
    
    # Customers
    customers = [
        (1, 'John', 'Doe', 'USA', 1),
        (2, 'Jane', 'Smith', 'USA', 2),
        (3, 'Robert', 'Johnson', 'Canada', 1),
        (4, 'Maria', 'Garcia', 'Mexico', 2),
        (5, 'Hans', 'Mueller', 'Germany', 3),
        (6, 'Pierre', 'Dubois', 'France', 1),
        (7, 'Giuseppe', 'Rossi', 'Italy', 2),
        (8, 'Anna', 'Kowalski', 'Poland', 3),
        (9, 'Sofia', 'Petrov', 'Russia', 1),
        (10, 'Carlos', 'Rodriguez', 'Spain', 2),
    ]
    cursor.executemany('INSERT INTO Customer VALUES (?, ?, ?, ?, ?)', customers)
    
    # Invoices with dates across multiple months and years
    invoices = [
        (1, 1, '2024-01-15', 'USA', 99.99),
        (2, 2, '2024-01-20', 'USA', 149.99),
        (3, 3, '2024-02-10', 'Canada', 79.99),
        (4, 4, '2024-02-15', 'Mexico', 89.99),
        (5, 5, '2024-03-05', 'Germany', 199.99),
        (6, 6, '2024-03-12', 'France', 119.99),
        (7, 7, '2024-04-01', 'Italy', 159.99),
        (8, 8, '2024-04-15', 'Poland', 99.99),
        (9, 9, '2024-05-10', 'Russia', 129.99),
        (10, 10, '2024-05-20', 'Spain', 189.99),
        (11, 1, '2024-06-05', 'USA', 109.99),
        (12, 2, '2024-06-15', 'USA', 139.99),
        (13, 3, '2024-07-10', 'Canada', 85.99),
        (14, 4, '2024-07-20', 'Mexico', 95.99),
        (15, 5, '2024-08-05', 'Germany', 205.99),
        (16, 6, '2024-08-15', 'France', 125.99),
        (17, 7, '2024-09-01', 'Italy', 165.99),
        (18, 8, '2024-09-15', 'Poland', 105.99),
        (19, 9, '2024-10-10', 'Russia', 135.99),
        (20, 10, '2024-10-20', 'Spain', 195.99),
        (21, 1, '2024-11-05', 'USA', 999.99),  # Anomaly
        (22, 2, '2024-11-15', 'USA', 149.99),
        (23, 3, '2024-12-10', 'Canada', 89.99),
        (24, 4, '2024-12-15', 'Mexico', 99.99),
    ]
    cursor.executemany('INSERT INTO Invoice VALUES (?, ?, ?, ?, ?)', invoices)
    
    # Invoice Lines
    invoice_lines = [
        (1, 1, 1, 1),
        (2, 1, 2, 1),
        (3, 2, 3, 2),
        (4, 3, 4, 1),
        (5, 4, 5, 1),
        (6, 5, 6, 3),
        (7, 6, 7, 1),
        (8, 7, 8, 2),
        (9, 8, 9, 1),
        (10, 9, 10, 1),
        (11, 10, 1, 2),
        (12, 11, 2, 1),
        (13, 12, 3, 2),
        (14, 13, 4, 1),
        (15, 14, 5, 1),
        (16, 15, 6, 3),
        (17, 16, 7, 1),
        (18, 17, 8, 2),
        (19, 18, 9, 1),
        (20, 19, 10, 1),
        (21, 20, 1, 2),
        (22, 21, 2, 5),  # Anomaly - high quantity
        (23, 22, 3, 2),
        (24, 23, 4, 1),
        (25, 24, 5, 1),
    ]
    cursor.executemany('INSERT INTO InvoiceLine VALUES (?, ?, ?, ?)', invoice_lines)
    
    conn.commit()
    conn.close()
    
    print(f"✓ Chinook database created at: {DB_PATH}")
    print(f"✓ Database ready for testing!")

if __name__ == "__main__":
    create_chinook_database()
