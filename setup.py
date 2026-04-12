#!/usr/bin/env python3
"""
Setup script for Medical Hub FastAPI Backend
This script helps with initial configuration and setup.
"""

import os
import sys
import subprocess
import secrets
from pathlib import Path

def create_env_file():
    """Create .env file from template"""
    if os.path.exists('.env'):
        print("✅ .env file already exists")
        return
    
    if not os.path.exists('env.example'):
        print("❌ env.example file not found")
        return
    
    # Copy env.example to .env
    with open('env.example', 'r') as f:
        content = f.read()
    
    # Generate a secure secret key
    secret_key = secrets.token_urlsafe(32)
    content = content.replace('your_secret_key_here_make_it_long_and_random', secret_key)
    
    with open('.env', 'w') as f:
        f.write(content)
    
    print("✅ Created .env file with generated secret key")
    print("⚠️  Please update the Supabase credentials in .env file")

def install_dependencies():
    """Install Python dependencies"""
    try:
        subprocess.run([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'], check=True)
        print("✅ Dependencies installed successfully")
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        return False
    return True

def create_media_directories():
    """Create media directories"""
    media_dir = Path('./media')
    profiles_dir = media_dir / 'profiles'
    reports_dir = media_dir / 'reports'
    
    profiles_dir.mkdir(parents=True, exist_ok=True)
    reports_dir.mkdir(parents=True, exist_ok=True)
    
    print("✅ Created media directories")

def check_database_connection():
    """Check if database connection is working"""
    try:
        from app.config import settings
        from app.database import engine
        from sqlalchemy import text
        
        # Test connection
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        
        print("✅ Database connection successful")
        return True
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
        print("⚠️  Please check your DATABASE_URL in .env file")
        return False

def run_migrations():
    """Run database migrations"""
    try:
        # Initialize alembic if not already done
        if not os.path.exists('alembic.ini'):
            subprocess.run(['alembic', 'init', 'alembic'], check=True)
            print("✅ Initialized Alembic")
        
        # Create initial migration
        subprocess.run(['alembic', 'revision', '--autogenerate', '-m', 'Initial migration'], check=True)
        print("✅ Created initial migration")
        
        # Run migrations
        subprocess.run(['alembic', 'upgrade', 'head'], check=True)
        print("✅ Database migrations completed")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Migration failed: {e}")
        return False

def main():
    """Main setup function"""
    print("🚀 Setting up Medical Hub FastAPI Backend...")
    print()
    
    # Step 1: Create .env file
    print("📝 Step 1: Creating environment file...")
    create_env_file()
    print()
    
    # Step 2: Install dependencies
    print("📦 Step 2: Installing dependencies...")
    if not install_dependencies():
        print("❌ Setup failed at dependency installation")
        return
    print()
    
    # Step 3: Create media directories
    print("📁 Step 3: Creating media directories...")
    create_media_directories()
    print()
    
    # Step 4: Check database connection
    print("🔗 Step 4: Checking database connection...")
    if not check_database_connection():
        print("⚠️  Please configure your database connection and run setup again")
        return
    print()
    
    # Step 5: Run migrations
    print("🗄️  Step 5: Running database migrations...")
    if not run_migrations():
        print("❌ Setup failed at database migration")
        return
    print()
    
    print("🎉 Setup completed successfully!")
    print()
    print("📋 Next steps:")
    print("1. Update your Supabase credentials in .env file")
    print("2. Run the application: python run.py")
    print("3. Access the API at: http://localhost:8000")
    print("4. View API docs at: http://localhost:8000/docs")

if __name__ == "__main__":
    main() 