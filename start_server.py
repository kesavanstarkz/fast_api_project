"""
Startup script for FastAPI User Web App
This script checks the environment and starts the server
"""
import sys
import os
from pathlib import Path

def check_environment():
    """Check if the environment is set up correctly"""
    print("=" * 60)
    print("FastAPI User Web App - Startup Check")
    print("=" * 60)
    
    # Check Python version
    if sys.version_info < (3, 8):
        print(f"[ERROR] Python 3.8+ required. Current: {sys.version}")
        return False
    else:
        print(f"[OK] Python version: {sys.version.split()[0]}")
    
    # Check if we're in the right directory
    app_dir = Path(__file__).parent / "app"
    if not app_dir.exists():
        print(f"[ERROR] App directory not found: {app_dir}")
        return False
    else:
        print(f"[OK] App directory found")
    
    # Check required packages
    required_packages = ['fastapi', 'uvicorn', 'sqlalchemy', 'jinja2']
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"[OK] {package} installed")
        except ImportError:
            missing_packages.append(package)
            print(f"[WARNING] {package} not found")
    
    if missing_packages:
        print(f"\n[INFO] Missing packages: {', '.join(missing_packages)}")
        print("[INFO] Install with: pip install -r requirements.txt")
        return False
    
    print("\n[SUCCESS] Environment check passed!")
    print("=" * 60)
    return True

if __name__ == "__main__":
    if not check_environment():
        print("\n[ERROR] Environment check failed. Please fix the issues above.")
        sys.exit(1)
    
    print("\nStarting server...")
    print("Server will be available at: http://localhost:8000")
    print("API docs at: http://localhost:8000/docs")
    print("Health check: http://localhost:8000/health")
    print("\nPress CTRL+C to stop the server\n")
    
    # Start uvicorn
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )

