"""
Script to create a dummy admin user
Run this script to create an admin user with known credentials

Usage:
    python create_admin.py

Make sure:
    1. PostgreSQL is running
    2. Database 'fastapi_db' exists
    3. Virtual environment is activated (if using one)
    4. All packages are installed: pip install -r requirements.txt
"""
import sys
import os
from pathlib import Path

# Add the app directory to the path
script_dir = Path(__file__).resolve().parent
sys.path.insert(0, str(script_dir))

try:
    from app.database import SessionLocal, test_connection
    from app.models import User
    from app.auth import hash_password
except ImportError as e:
    print("❌ Import Error!")
    print(f"   {e}")
    print("\n💡 Make sure:")
    print("   1. You're in the fastapi-user-webapp directory")
    print("   2. Virtual environment is activated (if using one)")
    print("   3. All packages are installed: pip install -r requirements.txt")
    sys.exit(1)

def create_admin_user():
    """Create an admin user with predefined credentials"""
    
    # Check database connection
    if not test_connection():
        print("❌ Database connection failed!")
        print("Please make sure PostgreSQL is running and the database is accessible.")
        return False
    
    db = SessionLocal()
    
    try:
        # Admin credentials
        admin_username = "admin"
        admin_email = "admin@example.com"
        admin_password = "admin123"
        
        # Check if admin already exists
        existing_user = db.query(User).filter(
            (User.username == admin_username) | (User.email == admin_email)
        ).first()
        
        if existing_user:
            print(f"⚠️  Admin user already exists!")
            print(f"   Username: {existing_user.username}")
            print(f"   Email: {existing_user.email}")
            print(f"   ID: {existing_user.id}")
            print("\nTo reset the password, delete the user first and run this script again.")
            return False
        
        # Create admin user
        admin_user = User(
            username=admin_username,
            email=admin_email,
            hashed_password=hash_password(admin_password),
            is_active=True
        )
        
        db.add(admin_user)
        db.commit()
        db.refresh(admin_user)
        
        print("=" * 60)
        print("✅ Admin user created successfully!")
        print("=" * 60)
        print(f"\n📋 Login Credentials:")
        print(f"   Username: {admin_username}")
        print(f"   Password: {admin_password}")
        print(f"   Email: {admin_email}")
        print(f"   User ID: {admin_user.id}")
        print("\n🔐 You can now login with these credentials at:")
        print("   http://localhost:8000/")
        print("=" * 60)
        
        return True
        
    except Exception as e:
        print(f"❌ Error creating admin user: {e}")
        db.rollback()
        return False
    finally:
        db.close()

if __name__ == "__main__":
    print("\n🔧 Creating Admin User...")
    print("-" * 60)
    success = create_admin_user()
    
    if not success:
        sys.exit(1)

