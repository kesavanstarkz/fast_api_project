"""
Simple test script to verify the application setup
Run this before starting the server to check for common issues
"""
import sys
import os
from pathlib import Path

def check_setup():
    """Check if the application is set up correctly"""
    print("Checking FastAPI User Web App setup...")
    print("-" * 50)
    
    errors = []
    warnings = []
    
    # Check Python version
    if sys.version_info < (3, 8):
        errors.append(f"Python 3.8+ required. Current: {sys.version}")
    else:
        print(f"[OK] Python version: {sys.version.split()[0]}")
    
    # Check if app directory exists
    app_dir = Path(__file__).parent / "app"
    if not app_dir.exists():
        errors.append(f"App directory not found: {app_dir}")
    else:
        print(f"[OK] App directory exists: {app_dir}")
    
    # Check required files
    required_files = [
        "app/main.py",
        "app/database.py",
        "app/models.py",
        "app/auth.py",
        "app/config.py",
        "app/routers/auth.py",
        "app/routers/users.py",
    ]
    
    for file_path in required_files:
        full_path = Path(__file__).parent / file_path
        if not full_path.exists():
            errors.append(f"Required file missing: {file_path}")
        else:
            print(f"[OK] Found: {file_path}")
    
    # Check templates
    templates_dir = Path(__file__).parent / "app" / "templates"
    if not templates_dir.exists():
        errors.append(f"Templates directory not found: {templates_dir}")
    else:
        template_files = list(templates_dir.glob("*.html"))
        if len(template_files) < 4:
            warnings.append(f"Expected at least 4 HTML templates, found {len(template_files)}")
        else:
            print(f"[OK] Templates directory exists with {len(template_files)} files")
    
    # Check static files
    static_dir = Path(__file__).parent / "app" / "static"
    if not static_dir.exists():
        warnings.append(f"Static directory not found: {static_dir}")
    else:
        css_file = static_dir / "style.css"
        if not css_file.exists():
            warnings.append(f"CSS file not found: {css_file}")
        else:
            print(f"[OK] Static files directory exists")
    
    # Check if packages can be imported
    try:
        import fastapi
        print(f"[OK] FastAPI installed: {fastapi.__version__}")
    except ImportError:
        errors.append("FastAPI not installed. Run: pip install -r requirements.txt")
    
    try:
        import sqlalchemy
        print(f"[OK] SQLAlchemy installed: {sqlalchemy.__version__}")
    except ImportError:
        errors.append("SQLAlchemy not installed. Run: pip install -r requirements.txt")
    
    try:
        import jinja2
        print(f"[OK] Jinja2 installed: {jinja2.__version__}")
    except ImportError:
        errors.append("Jinja2 not installed. Run: pip install -r requirements.txt")
    
    # Summary
    print("-" * 50)
    if errors:
        print(f"\n❌ ERRORS FOUND ({len(errors)}):")
        for error in errors:
            print(f"  - {error}")
        return False
    else:
        print("\n[SUCCESS] All checks passed!")
        if warnings:
            print(f"\n⚠️  WARNINGS ({len(warnings)}):")
            for warning in warnings:
                print(f"  - {warning}")
        print("\nYou can now start the server with:")
        print("  uvicorn app.main:app --reload")
        return True

if __name__ == "__main__":
    success = check_setup()
    sys.exit(0 if success else 1)

