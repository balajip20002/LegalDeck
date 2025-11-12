# LegalDeck Setup Guide

## Quick Start

### 1. Backend Setup (5 minutes)

```bash
# Navigate to backend
cd legaldeck-backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file (copy from .env.example)
# Edit .env with your MongoDB connection details

# Run migrations
python manage.py makemigrations
python manage.py migrate

# Seed sample data
python seed_data.py

# Start server
python manage.py runserver
```

Backend will run on `http://localhost:8000`

### 2. Frontend Setup (3 minutes)

```bash
# Navigate to frontend
cd legaldeck-frontend

# Install dependencies
npm install

# Start development server
npm start
```

Frontend will run on `http://localhost:5173`

### 3. MongoDB Setup

#### Option A: Local MongoDB

1. Install MongoDB from [mongodb.com](https://www.mongodb.com/try/download/community)
2. Start MongoDB service:
   ```bash
   mongod
   ```
3. Verify it's running:
   ```bash
   mongosh
   ```

#### Option B: MongoDB Atlas (Cloud)

1. Create account at [mongodb.com/cloud/atlas](https://www.mongodb.com/cloud/atlas)
2. Create a free cluster
3. Get connection string
4. Update `DB_HOST` in `.env` file

### 4. Redis Setup (Optional - for WebSockets)

For production WebSocket support, install Redis:

```bash
# macOS
brew install redis
brew services start redis

# Windows
# Download from https://redis.io/download

# Linux
sudo apt-get install redis-server
sudo systemctl start redis
```

For development, Django Channels will use in-memory channel layer if Redis is not available.

## Testing the Application

1. **Register a new account:**
   - Go to `http://localhost:5173/register`
   - Create a Client or Lawyer account

2. **Or use test accounts:**
   - Client: `client1@example.com` / `client123`
   - Lawyer: `lawyer1@example.com` / `lawyer123`

3. **Test Features:**
   - Login and view dashboard
   - Search for lawyers (as client)
   - Book a consultation
   - Upload documents
   - Test payment flow

## Common Issues

### MongoDB Connection Error
- Ensure MongoDB is running: `mongod`
- Check connection string in `.env`
- Verify MongoDB is accessible on port 27017

### Port Already in Use
- Backend: Change port in `runserver` command: `python manage.py runserver 8001`
- Frontend: Change port in `vite.config.js`

### Module Not Found
- Ensure virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt` or `npm install`

### CORS Errors
- Check `CORS_ALLOWED_ORIGINS` in `settings.py`
- Verify frontend proxy configuration in `vite.config.js`

## Production Deployment

### Backend
1. Set `DEBUG=False` in `.env`
2. Update `ALLOWED_HOSTS` in `settings.py`
3. Use production database
4. Set up proper SSL certificates
5. Use Daphne for ASGI server:
   ```bash
   daphne -b 0.0.0.0 -p 8000 legaldeck.asgi:application
   ```

### Frontend
1. Build production bundle:
   ```bash
   npm run build
   ```
2. Serve `dist/` folder with Nginx or Apache
3. Configure reverse proxy for API calls

## API Documentation

Once backend is running, access:
- Swagger UI: `http://localhost:8000/swagger/`
- ReDoc: `http://localhost:8000/redoc/`

## Support

For issues, check:
1. MongoDB is running
2. All dependencies are installed
3. Environment variables are set correctly
4. Ports are not in use

