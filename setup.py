"""
Setup script for the Data Monitoring Dashboard.
Handles environment setup, dependency installation, and database initialization.
"""

import os
import sys
import subprocess
import json
from pathlib import Path


def install_dependencies():
    """Install required Python packages."""
    print("Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✓ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Failed to install dependencies: {e}")
        return False


def create_directories():
    """Create necessary directories."""
    print("Creating project directories...")
    directories = [
        "outputs/csv",
        "outputs/graphs",
        "logs",
        "queries"
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"  ✓ {directory}")
    
    return True


def verify_database():
    """Verify database file exists."""
    print("Checking database...")
    
    db_path = Path("Chinook.db")
    
    if db_path.exists():
        print(f"  ✓ Database found: {db_path}")
        return True
    else:
        print(f"  ⚠ Database not found at {db_path}")
        print("  Please place your database file in the project root directory")
        print("  Or update config/database_config.py with the correct path")
        return False


def setup_project():
    """Run complete project setup."""
    print("\n" + "=" * 60)
    print("DATA MONITORING DASHBOARD - SETUP")
    print("=" * 60 + "\n")
    
    # Create directories
    if not create_directories():
        print("\n✗ Setup failed: Could not create directories")
        return False
    
    print()
    
    # Install dependencies
    if not install_dependencies():
        print("\n✗ Setup failed: Could not install dependencies")
        return False
    
    print()
    
    # Verify database
    verify_database()
    
    print("\n" + "=" * 60)
    print("SETUP COMPLETE!")
    print("=" * 60)
    print("\nNext steps:")
    print("1. Ensure Chinook.db is in the project root directory")
    print("2. Run: python main.py")
    print("3. Open outputs/dashboard.html in your browser")
    print("\nFor configuration help, see README.md\n")
    
    return True


if __name__ == "__main__":
    success = setup_project()
    sys.exit(0 if success else 1)
