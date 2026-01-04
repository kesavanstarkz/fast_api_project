# Admin User Credentials

## Default Admin Account

After running the `create_admin.py` script, you can login with:

```
Username: admin
Password: admin123
Email: admin@example.com
```

## How to Create Admin User

### Option 1: Run the Script (Recommended)

```bash
# Make sure you're in the fastapi-user-webapp directory
cd fastapi-user-webapp

# Activate virtual environment (if using one)
# Windows:
fastapi_venv\Scripts\activate

# Linux/Mac:
source fastapi_venv/bin/activate

# Run the script
python create_admin.py
```

### Option 2: Create via Registration

1. Start the server: `uvicorn app.main:app --reload`
2. Go to: `http://localhost:8000/register`
3. Register with:
   - Username: `admin`
   - Email: `admin@example.com`
   - Password: `admin123`

## Security Note

⚠️ **Important**: These are default credentials for development only!

In production:
- Change the admin password immediately
- Use strong, unique passwords
- Consider implementing role-based access control (RBAC)
- Never commit credentials to version control

## Login

Once created, login at:
- URL: `http://localhost:8000/`
- Username: `admin`
- Password: `admin123`

