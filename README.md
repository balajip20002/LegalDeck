# LegalDeck - Online Legal Consultation Platform

A complete, production-ready full-stack web application for online legal consultations with real-time video chat, document management, and payment processing.

## 🚀 Tech Stack

- **Frontend:** React.js (Vite), TailwindCSS, React Router, Axios, Socket.IO Client
- **Backend:** Django REST Framework, Django Channels (WebSockets)
- **Database:** MongoDB (via Djongo)
- **Real-Time:** WebRTC for video chat, Django Channels for signaling
- **Authentication:** JWT (JSON Web Tokens)
- **Payment:** QR-based payment simulation

## 📁 Project Structure

```
legaldeck/
├── legaldeck-backend/          # Django backend
│   ├── accounts/               # User authentication & profiles
│   ├── lawyers/                # Lawyer profiles & discovery
│   ├── consultations/          # Booking & consultation management
│   ├── documents/              # Encrypted document management
│   ├── chat/                   # WebRTC video chat signaling
│   ├── payments/               # Payment processing
│   └── legaldeck/              # Django project settings
├── legaldeck-frontend/         # React frontend
│   ├── src/
│   │   ├── components/         # React components
│   │   ├── services/           # API services
│   │   └── utils/              # Utility functions
│   └── public/
└── docs/                       # Documentation
```

## 🛠️ Installation & Setup

### Prerequisites

- Python 3.8+
- Node.js 16+
- MongoDB (running locally or remote)
- Redis (for Django Channels - optional, can use in-memory for development)

### Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd legaldeck-backend
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   Create a `.env` file in `legaldeck-backend/`:
   ```env
   SECRET_KEY=your-secret-key-here
   DEBUG=True
   DB_NAME=legaldeck_db
   DB_HOST=mongodb://localhost:27017/
   DB_USER=
   DB_PASSWORD=
   DB_AUTH_SOURCE=admin
   ENCRYPTION_KEY=your-32-byte-encryption-key-here
   ```

5. **Run migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create superuser (optional):**
   ```bash
   python manage.py createsuperuser
   ```

7. **Seed sample data:**
   ```bash
   python seed_data.py
   ```

8. **Run the server:**
   ```bash
   python manage.py runserver
   ```
   
   Or with Daphne for WebSocket support:
   ```bash
   daphne -b 0.0.0.0 -p 8000 legaldeck.asgi:application
   ```

### Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd legaldeck-frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Start development server:**
   ```bash
   npm start
   # or
   npm run dev
   ```

   The frontend will run on `http://localhost:5173`

## 🗄️ MongoDB Setup

### Local MongoDB Installation

1. **Install MongoDB:**
   - Windows: Download from [MongoDB Download Center](https://www.mongodb.com/try/download/community)
   - macOS: `brew install mongodb-community`
   - Linux: Follow [MongoDB Installation Guide](https://docs.mongodb.com/manual/installation/)

2. **Start MongoDB:**
   ```bash
   mongod
   ```

3. **Verify connection:**
   ```bash
   mongosh
   ```

### MongoDB Atlas (Cloud)

If using MongoDB Atlas, update the `DB_HOST` in `.env`:
```env
DB_HOST=mongodb+srv://username:password@cluster.mongodb.net/
```

## 🔐 Default Test Accounts

After running `seed_data.py`, you can use these accounts:

### Clients:
- Email: `client1@example.com` / Password: `client123`
- Email: `client2@example.com` / Password: `client123`

### Lawyers:
- Email: `lawyer1@example.com` / Password: `lawyer123`
- Email: `lawyer2@example.com` / Password: `lawyer123`
- Email: `lawyer3@example.com` / Password: `lawyer123`

## 📡 API Endpoints

### Authentication
- `POST /api/auth/register/` - Register new user
- `POST /api/auth/login/` - Login user
- `GET /api/auth/profile/` - Get user profile
- `PUT /api/auth/profile/update/` - Update user profile
- `POST /api/auth/token/refresh/` - Refresh JWT token

### Lawyers
- `GET /api/lawyers/profiles/` - List all lawyers
- `GET /api/lawyers/profiles/search/` - Search lawyers
- `GET /api/lawyers/profiles/{id}/` - Get lawyer details
- `POST /api/lawyers/profiles/create_profile/` - Create lawyer profile

### Consultations
- `GET /api/consultations/` - List consultations
- `POST /api/consultations/` - Create consultation
- `GET /api/consultations/{id}/` - Get consultation details
- `POST /api/consultations/{id}/accept/` - Accept consultation (lawyer)
- `POST /api/consultations/{id}/reject/` - Reject consultation (lawyer)
- `POST /api/consultations/{id}/complete/` - Complete consultation
- `GET /api/consultations/upcoming/` - Get upcoming consultations

### Documents
- `GET /api/documents/` - List documents
- `POST /api/documents/` - Upload document
- `GET /api/documents/{id}/download/` - Download document
- `DELETE /api/documents/{id}/` - Delete document

### Payments
- `GET /api/payments/` - List payments
- `POST /api/payments/` - Create payment
- `POST /api/payments/{id}/verify_payment/` - Verify payment

### Chat
- `POST /api/chat/generate-room/` - Generate video chat room token

### API Documentation
- Swagger UI: `http://localhost:8000/swagger/`
- ReDoc: `http://localhost:8000/redoc/`

## 🎯 Features

### ✅ Implemented Features

1. **User Authentication & Authorization**
   - JWT-based authentication
   - Role-based access control (Client/Lawyer)
   - Secure password hashing with bcrypt

2. **Lawyer Discovery**
   - Search by specialization, location, rating
   - Filter by hourly rate
   - Pagination support

3. **Consultation Management**
   - Book appointments with lawyers
   - Accept/reject bookings (lawyers)
   - View consultation history
   - Status tracking

4. **Document Management**
   - Upload documents
   - Encrypted storage
   - Download documents
   - Delete documents

5. **Real-Time Video Chat**
   - WebRTC integration
   - Signaling via Django Channels
   - Video/audio controls

6. **Payment Processing**
   - QR code generation
   - Payment simulation
   - Transaction tracking

7. **Responsive UI**
   - Modern design with TailwindCSS
   - Mobile-friendly
   - Intuitive navigation

## 🧪 Testing

### Backend Tests

Create test files in each app's `tests.py`:

```bash
python manage.py test
```

### Frontend Tests

```bash
cd legaldeck-frontend
npm test
```

## 🚀 Deployment

### Backend Deployment

1. Set `DEBUG=False` in production
2. Update `ALLOWED_HOSTS` in `settings.py`
3. Use environment variables for sensitive data
4. Set up proper MongoDB connection
5. Configure Redis for Channels
6. Use a production ASGI server (Daphne)

### Frontend Deployment

1. Build the production bundle:
   ```bash
   npm run build
   ```

2. Serve the `dist/` folder with a web server (Nginx, Apache, etc.)

## 📝 Environment Variables

### Backend (.env)
- `SECRET_KEY` - Django secret key
- `DEBUG` - Debug mode (True/False)
- `DB_NAME` - MongoDB database name
- `DB_HOST` - MongoDB connection string
- `DB_USER` - MongoDB username (optional)
- `DB_PASSWORD` - MongoDB password (optional)
- `ENCRYPTION_KEY` - 32-byte key for document encryption

## 🔒 Security Features

- JWT token authentication
- Password hashing with bcrypt
- Document encryption
- CORS configuration
- Input validation
- SQL injection protection (via Django ORM)

## 📚 Additional Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [React Documentation](https://react.dev/)
- [MongoDB Documentation](https://docs.mongodb.com/)
- [WebRTC Documentation](https://webrtc.org/)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

## 🐛 Troubleshooting

### MongoDB Connection Issues
- Ensure MongoDB is running: `mongod`
- Check connection string in `.env`
- Verify MongoDB port (default: 27017)

### WebSocket Connection Issues
- Ensure Redis is running (or use in-memory channel layer)
- Check Django Channels configuration
- Verify WebSocket URL in frontend

### CORS Issues
- Update `CORS_ALLOWED_ORIGINS` in `settings.py`
- Check frontend proxy configuration

## 📞 Support

For issues and questions, please open an issue on the repository.

---

**Built with ❤️ for legal professionals and clients**
