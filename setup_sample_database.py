"""
One-time database setup script for testing the dashboard.
Creates sample Chinook-like database with random test data.
Run this once, then delete it. NOT part of the main project.
"""

import sqlite3
import random
from datetime import datetime, timedelta
from pathlib import Path

def setup_sample_database(db_path="Chinook.db"):
    """Create and populate sample database for dashboard testing."""
    
    db_path = Path(db_path)
    
    # Remove existing database if it exists
    if db_path.exists():
        db_path.unlink()
        print(f"Removed existing {db_path}")
    
    # Connect to new database
    conn = sqlite3.connect(str(db_path))
    cursor = conn.cursor()
    
    print("Creating tables...")
    
    # Create Genre table
    cursor.execute('''
        CREATE TABLE Genre (
            GenreId INTEGER PRIMARY KEY,
            Name TEXT NOT NULL
        )
    ''')
    
    # Create MediaType table
    cursor.execute('''
        CREATE TABLE MediaType (
            MediaTypeId INTEGER PRIMARY KEY,
            Name TEXT NOT NULL
        )
    ''')
    
    # Create Artist table
    cursor.execute('''
        CREATE TABLE Artist (
            ArtistId INTEGER PRIMARY KEY,
            Name TEXT NOT NULL
        )
    ''')
    
    # Create Album table
    cursor.execute('''
        CREATE TABLE Album (
            AlbumId INTEGER PRIMARY KEY,
            Title TEXT NOT NULL,
            ArtistId INTEGER NOT NULL,
            FOREIGN KEY (ArtistId) REFERENCES Artist(ArtistId)
        )
    ''')
    
    # Create Track table
    cursor.execute('''
        CREATE TABLE Track (
            TrackId INTEGER PRIMARY KEY,
            Name TEXT NOT NULL,
            AlbumId INTEGER,
            MediaTypeId INTEGER NOT NULL,
            GenreId INTEGER NOT NULL,
            Milliseconds INTEGER,
            FOREIGN KEY (AlbumId) REFERENCES Album(AlbumId),
            FOREIGN KEY (MediaTypeId) REFERENCES MediaType(MediaTypeId),
            FOREIGN KEY (GenreId) REFERENCES Genre(GenreId)
        )
    ''')
    
    # Create Playlist table
    cursor.execute('''
        CREATE TABLE Playlist (
            PlaylistId INTEGER PRIMARY KEY,
            Name TEXT NOT NULL
        )
    ''')
    
    # Create PlaylistTrack table
    cursor.execute('''
        CREATE TABLE PlaylistTrack (
            PlaylistId INTEGER,
            TrackId INTEGER,
            PRIMARY KEY (PlaylistId, TrackId),
            FOREIGN KEY (PlaylistId) REFERENCES Playlist(PlaylistId),
            FOREIGN KEY (TrackId) REFERENCES Track(TrackId)
        )
    ''')
    
    # Create Employee table
    cursor.execute('''
        CREATE TABLE Employee (
            EmployeeId INTEGER PRIMARY KEY,
            FirstName TEXT NOT NULL,
            LastName TEXT NOT NULL,
            Title TEXT,
            ReportsTo INTEGER
        )
    ''')
    
    # Create Customer table
    cursor.execute('''
        CREATE TABLE Customer (
            CustomerId INTEGER PRIMARY KEY,
            FirstName TEXT NOT NULL,
            LastName TEXT NOT NULL,
            Company TEXT,
            City TEXT,
            Country TEXT,
            SupportRepId INTEGER,
            FOREIGN KEY (SupportRepId) REFERENCES Employee(EmployeeId)
        )
    ''')
    
    # Create Invoice table
    cursor.execute('''
        CREATE TABLE Invoice (
            InvoiceId INTEGER PRIMARY KEY,
            CustomerId INTEGER NOT NULL,
            InvoiceDate TEXT NOT NULL,
            BillingCity TEXT,
            BillingCountry TEXT,
            Total REAL NOT NULL,
            FOREIGN KEY (CustomerId) REFERENCES Customer(CustomerId)
        )
    ''')
    
    # Create InvoiceLine table
    cursor.execute('''
        CREATE TABLE InvoiceLine (
            InvoiceLineId INTEGER PRIMARY KEY,
            InvoiceId INTEGER NOT NULL,
            TrackId INTEGER NOT NULL,
            Quantity INTEGER NOT NULL,
            UnitPrice REAL NOT NULL,
            FOREIGN KEY (InvoiceId) REFERENCES Invoice(InvoiceId),
            FOREIGN KEY (TrackId) REFERENCES Track(TrackId)
        )
    ''')
    
    print("Inserting sample data...")
    
    # Insert Genres
    genres = ['Rock', 'Pop', 'Jazz', 'Classical', 'Hip-Hop', 'Electronic', 'Country', 'Latin', 'Metal', 'R&B']
    for i, genre in enumerate(genres, 1):
        cursor.execute('INSERT INTO Genre VALUES (?, ?)', (i, genre))
    
    # Insert MediaTypes
    media_types = ['MPEG audio file', 'Protected AAC audio file', 'Protected MPEG-4 video file', 'Purchased AAC audio file', 'AAC audio file']
    for i, media_type in enumerate(media_types, 1):
        cursor.execute('INSERT INTO MediaType VALUES (?, ?)', (i, media_type))
    
    # Insert Artists
    artists = ['The Beatles', 'Queen', 'David Bowie', 'Pink Floyd', 'Led Zeppelin', 
               'Metallica', 'The Rolling Stones', 'AC/DC', 'Black Sabbath', 'Jimi Hendrix']
    for i, artist in enumerate(artists, 1):
        cursor.execute('INSERT INTO Artist VALUES (?, ?)', (i, artist))
    
    # Insert Albums
    album_titles = [
        ('Abbey Road', 1), ('A Night at the Opera', 2), ('Ziggy Stardust', 3),
        ('The Wall', 4), ('IV', 5), ('Master of Puppets', 6), ('Exile on Main St.', 7),
        ('Back in Black', 8), ('Paranoid', 9), ('Are You Experienced', 10),
        ('The Dark Side of the Moon', 4), ('Houses of the Holy', 5), ('The Song Remains the Same', 5),
        ('Appetite for Destruction', 6), ('Use Your Illusion I', 6)
    ]
    for i, (title, artist_id) in enumerate(album_titles, 1):
        cursor.execute('INSERT INTO Album VALUES (?, ?, ?)', (i, title, artist_id))
    
    # Insert Tracks
    track_names = [
        'Come Together', 'Something', 'Maxwell\'s Silver Hammer', 'Oh! Darling', 'Octopus\'s Garden',
        'Bohemian Rhapsody', 'Another One Bites the Dust', 'Don\'t Stop Me Now', 'Somebody to Love',
        'Under Pressure', 'Space Oddity', 'Changes', 'Starman', 'Suffragette City',
        'Comfortably Numb', 'Run Like Hell', 'Money', 'Brain Damage',
        'Whole Lotta Love', 'Black Dog', 'Rock and Roll', 'Stairway to Heaven',
        'Enter Sandman', 'The Unforgiven', 'Nothing Else Matters', 'Sad But True'
    ]
    
    for i, track in enumerate(track_names, 1):
        album_id = (i % len(album_titles)) + 1
        genre_id = (i % len(genres)) + 1
        media_id = (i % len(media_types)) + 1
        duration = random.randint(150000, 450000)  # 2.5 to 7.5 minutes
        cursor.execute(
            'INSERT INTO Track VALUES (?, ?, ?, ?, ?, ?)',
            (i, track, album_id, media_id, genre_id, duration)
        )
    
    # Insert Playlists
    playlist_names = ['Rock Classics', 'Chill Vibes', 'Party Mix', 'Workout', 'Relaxation', 'Focus']
    for i, playlist in enumerate(playlist_names, 1):
        cursor.execute('INSERT INTO Playlist VALUES (?, ?)', (i, playlist))
    
    # Insert PlaylistTracks
    for playlist_id in range(1, len(playlist_names) + 1):
        track_ids = random.sample(range(1, len(track_names) + 1), random.randint(3, 8))
        for track_id in track_ids:
            cursor.execute('INSERT INTO PlaylistTrack VALUES (?, ?)', (playlist_id, track_id))
    
    # Insert Employees
    employee_data = [
        ('Andrew', 'Adams', 'General Manager', None),
        ('Nancy', 'Edwards', 'Sales Manager', 1),
        ('Jane', 'Peacock', 'Sales Staff', 2),
        ('Margaret', 'Park', 'Sales Staff', 2),
        ('Steve', 'Johnson', 'Sales Support Agent', 2),
        ('Michael', 'Mitchell', 'IT Staff', 1),
        ('Robert', 'King', 'IT Staff', 6),
    ]
    for i, (first, last, title, reports_to) in enumerate(employee_data, 1):
        cursor.execute(
            'INSERT INTO Employee VALUES (?, ?, ?, ?, ?)',
            (i, first, last, title, reports_to)
        )
    
    # Insert Customers
    countries = ['USA', 'Canada', 'UK', 'Germany', 'France', 'Spain', 'Italy', 'Australia', 'Brazil', 'India']
    cities = ['New York', 'Los Angeles', 'Toronto', 'London', 'Berlin', 'Paris', 'Madrid', 'Sydney', 'Rio', 'Mumbai']
    customer_names = [
        ('John', 'Smith'), ('Jane', 'Doe'), ('Robert', 'Brown'), ('Mary', 'Johnson'), ('James', 'Williams'),
        ('Patricia', 'Davis'), ('Michael', 'Miller'), ('Linda', 'Wilson'), ('David', 'Moore'), ('Barbara', 'Taylor'),
        ('Richard', 'Anderson'), ('Susan', 'Thomas'), ('Joseph', 'Jackson'), ('Jessica', 'White'), ('Thomas', 'Harris')
    ]
    
    for i, (first, last) in enumerate(customer_names, 1):
        country = random.choice(countries)
        city = random.choice(cities)
        support_rep = random.randint(1, 7)
        cursor.execute(
            'INSERT INTO Customer VALUES (?, ?, ?, ?, ?, ?, ?)',
            (i, first, last, f'{first} Corp', city, country, support_rep)
        )
    
    # Insert Invoices (spanning 2 years)
    base_date = datetime(2023, 1, 1)
    invoice_id = 1
    
    for month_offset in range(24):  # 2 years of data
        invoice_date = base_date + timedelta(days=30 * month_offset)
        
        # 3-5 invoices per month
        for _ in range(random.randint(3, 5)):
            customer_id = random.randint(1, len(customer_names))
            total = round(random.uniform(50, 500), 2)
            
            cursor.execute(
                'INSERT INTO Invoice VALUES (?, ?, ?, ?, ?, ?)',
                (invoice_id, customer_id, invoice_date.strftime('%Y-%m-%d'), 
                 random.choice(cities), random.choice(countries), total)
            )
            
            # Insert invoice lines (1-3 items per invoice)
            for _ in range(random.randint(1, 3)):
                track_id = random.randint(1, len(track_names))
                quantity = random.randint(1, 3)
                unit_price = round(random.uniform(0.99, 2.99), 2)
                
                cursor.execute(
                    'INSERT INTO InvoiceLine VALUES (?, ?, ?, ?, ?)',
                    (invoice_id * 10 + _, invoice_id, track_id, quantity, unit_price)
                )
            
            invoice_id += 1
    
    # Commit and close
    conn.commit()
    conn.close()
    
    print(f"\n✓ Database created successfully at: {db_path}")
    print(f"✓ Created {len(genres)} genres")
    print(f"✓ Created {len(media_types)} media types")
    print(f"✓ Created {len(artists)} artists")
    print(f"✓ Created {len(album_titles)} albums")
    print(f"✓ Created {len(track_names)} tracks")
    print(f"✓ Created {len(playlist_names)} playlists")
    print(f"✓ Created {len(employee_data)} employees")
    print(f"✓ Created {len(customer_names)} customers")
    print(f"✓ Created {invoice_id - 1} invoices with line items")
    print(f"\n✓ Database is ready to use with the dashboard!")
    print(f"\nNext steps:")
    print(f"1. Place Chinook.db in the project root: {Path('Chinook.db').absolute()}")
    print(f"2. Delete this script (setup_sample_database.py) - it's not needed anymore")
    print(f"3. Run: python main.py or run.bat (Windows) / bash run.sh (macOS/Linux)")

if __name__ == "__main__":
    setup_sample_database()
