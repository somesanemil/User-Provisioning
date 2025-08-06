# User Provisioning System

A modern web application for managing user provisioning with company, role, and application access management. Built with React TypeScript, FastAPI, and PostgreSQL.

## 🚀 Features

### User Management
- **Create Users**: Add new users with comprehensive details
- **Edit Users**: Modify existing user information and permissions
- **Delete Users**: Remove users from the system
- **View User Details**: Detailed user information with roles and application access
- **User Types**: Support for Employee and Customer user types
- **Pagination**: Efficient user list with pagination

### Company Management
- **Multi-Company Support**: Manage users across different companies
- **Company Types**: Customer, Partner, and Internal company types
- **User Limits**: Configurable maximum users per company

### Role-Based Access Control
- **Role Assignment**: Assign multiple roles to users
- **Role Management**: Admin, User, Manager, and Viewer roles
- **Flexible Permissions**: Easy to extend with new roles

### Application Access Management
- **Application Subscriptions**: Company-level application access control
- **User Application Access**: Individual user access to applications
- **Multiple Applications**: PolicyAgent, KnowledgeAgent, CustomerPortal

### Advanced Features
- **Type Safety**: Full TypeScript support for frontend
- **Form Validation**: Comprehensive client-side validation with React Hook Form
- **Real-time Feedback**: Toast notifications for user actions
- **Auto-Seeding**: Automatic database initialization
- **Responsive Design**: Works on desktop and mobile
- **API Documentation**: Interactive API docs with FastAPI

## 🛠️ Technology Stack

### Frontend
- **React 18.2.0** - Modern React with hooks
- **TypeScript 4.9.5** - Type safety and better development experience
- **React Router DOM 6.8.0** - Client-side routing
- **React Hook Form 7.47.0** - Form management and validation
- **React Hot Toast 2.4.1** - User notifications
- **Lucide React 0.294.0** - Modern icons
- **Tailwind CSS 3.3.0** - Utility-first CSS framework

### Backend
- **FastAPI 0.104.1** - Modern Python web framework
- **SQLAlchemy 2.0.23** - Database ORM
- **PostgreSQL** - Relational database
- **Pydantic 2.5.0** - Data validation and serialization
- **Uvicorn 0.24.0** - ASGI server
- **Alembic 1.12.1** - Database migrations

### Infrastructure
- **Docker** - Containerization
- **Docker Compose** - Multi-container orchestration
- **Nginx** - Web server (production frontend)

## 📋 Prerequisites

### Required Software
- **Docker Desktop** (includes Docker Engine and Docker Compose)
  - [Windows](https://docs.docker.com/desktop/install/windows/)
  - [macOS](https://docs.docker.com/desktop/install/mac/)
  - [Linux](https://docs.docker.com/desktop/install/linux/)

### System Requirements
- **RAM**: Minimum 4GB, Recommended 8GB+
- **Storage**: At least 2GB free space
- **OS**: Windows 10+, macOS 10.15+, or Linux (Ubuntu 18.04+)

## 🚀 Quick Start

### Option 1: Automated Setup (Recommended)

#### For Linux/macOS:
```bash
# Clone the repository
git clone <repository-url>
cd provision

# Make setup script executable
chmod +x setup.sh

# Run setup (development mode)
./setup.sh

# Or run setup in production mode
./setup.sh --production

# Or clean setup (removes existing containers)
./setup.sh --clean
```

#### For Windows:
```cmd
# Clone the repository
git clone <repository-url>
cd provision

# Run setup (development mode)
setup.bat

# Or run setup in production mode
setup.bat --production

# Or clean setup (removes existing containers)
setup.bat --clean
```

### Option 2: Manual Setup

#### 1. Clone the Repository
```bash
git clone <repository-url>
cd provision
```

#### 2. Configure Environment
```bash
# Copy environment template
cp env.example .env

# Edit .env file with your configuration
# (Optional: modify database credentials, ports, etc.)
```

#### 3. Start the Application

**Development Mode:**
```bash
# Start all services
docker compose up -d

# Or with build
docker compose up --build -d
```

**Production Mode:**
```bash
# Start production services
docker compose -f docker-compose.prod.yml up -d

# Or with build
docker compose -f docker-compose.prod.yml up --build -d
```

#### 4. Access the Application
- **Frontend**: http://localhost:3000 (dev) or http://localhost:80 (prod)
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

## 🔧 Configuration

### Environment Variables

The application uses environment variables for configuration. Copy `env.example` to `.env` and modify as needed:

```bash
# Database Configuration
POSTGRES_DB=provision_db
POSTGRES_USER=postgres
POSTGRES_PASSWORD=your_secure_password_here
POSTGRES_PORT=5432

# Application Ports
BACKEND_PORT=8000
FRONTEND_PORT=3000

# Environment Settings
ENVIRONMENT=development
LOG_LEVEL=info

# Frontend Configuration
REACT_APP_API_URL=http://localhost:8000
```

### Production Configuration

For production deployment, consider:

1. **Secure Passwords**: Use strong, unique passwords
2. **HTTPS**: Configure SSL certificates
3. **Database**: Use external PostgreSQL instance
4. **Environment**: Set `ENVIRONMENT=production`
5. **Logging**: Configure proper log rotation

## 📁 Project Structure

```
provision/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py              # FastAPI application entry point
│   │   ├── core/
│   │   │   ├── config.py        # Configuration settings
│   │   │   └── database.py      # Database configuration
│   │   ├── models/
│   │   │   └── models.py        # SQLAlchemy models
│   │   ├── schemas/
│   │   │   └── schemas.py       # Pydantic schemas
│   │   ├── crud/
│   │   │   └── crud.py          # Database operations
│   │   └── api/
│   │       ├── deps.py          # Dependencies
│   │       └── v1/
│   │           ├── api.py       # API router
│   │           └── endpoints/   # API endpoints
│   │               ├── users.py
│   │               ├── companies.py
│   │               ├── roles.py
│   │               └── applications.py
│   ├── Dockerfile               # Production build
│   ├── Dockerfile.dev           # Development build
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── layout/          # Layout components
│   │   │   │   ├── Header.tsx
│   │   │   │   ├── Layout.tsx
│   │   │   │   └── index.ts
│   │   │   ├── UserForm.tsx     # User creation/editing form
│   │   │   ├── UserList.tsx     # User list with pagination
│   │   │   └── UserDetail.tsx   # User detail modal
│   │   ├── pages/
│   │   │   └── users/           # User pages
│   │   │       ├── UserListPage.tsx
│   │   │       ├── AddUserPage.tsx
│   │   │       ├── EditUserPage.tsx
│   │   │       └── index.ts
│   │   ├── hooks/               # Custom React hooks
│   │   │   ├── useUsers.ts
│   │   │   ├── useFormData.ts
│   │   │   └── index.ts
│   │   ├── services/            # API services
│   │   │   └── api/
│   │   │       ├── userService.ts
│   │   │       ├── formDataService.ts
│   │   │       └── index.ts
│   │   ├── utils/               # Utility functions
│   │   │   ├── validation.ts
│   │   │   ├── formatting.ts
│   │   │   └── index.ts
│   │   ├── types/               # TypeScript types
│   │   │   ├── api.ts
│   │   │   └── index.ts
│   │   ├── App.tsx              # Main application component
│   │   ├── index.tsx            # Application entry point
│   │   └── index.css            # Global styles
│   ├── Dockerfile               # Production build with Nginx
│   ├── Dockerfile.dev           # Development build
│   ├── nginx.conf               # Nginx configuration
│   ├── package.json
│   └── tailwind.config.js
├── docker-compose.yml           # Development configuration
├── docker-compose.prod.yml      # Production configuration
├── setup.sh                     # Linux/macOS setup script
├── setup.bat                    # Windows setup script
├── env.example                  # Environment template
├── tables.sql                   # Database schema
└── README.md
```

## 🛠️ Development

### Prerequisites for Development
- **Node.js 16+** (for frontend development)
- **Python 3.8+** (for backend development)
- **Git** (for version control)

### Frontend Development
```bash
cd frontend
npm install
npm start
```

### Backend Development
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Database Management
```bash
# Clear database
docker exec -it provision_postgres psql -U postgres -d provision_db -c "TRUNCATE demo.users, demo.companies, demo.company_domains, demo.customer_assignments, demo.roles, demo.user_roles, demo.user_usage, demo.user_usage_details, demo.company_usage, demo.applications, demo.company_subscriptions, demo.user_application_access RESTART IDENTITY CASCADE;"

# Restart backend to trigger auto-seeding
docker compose restart backend
```

## 🌐 API Endpoints

### User Management
- `GET /api/v1/users/` - Get paginated users
- `GET /api/v1/users/{user_id}` - Get specific user details
- `POST /api/v1/users/` - Create a new user
- `PUT /api/v1/users/{user_id}` - Update user information
- `DELETE /api/v1/users/{user_id}` - Delete a user

### Data Endpoints
- `GET /api/v1/companies/` - Get all companies
- `GET /api/v1/roles/` - Get all roles
- `GET /api/v1/applications/` - Get all applications

### System Endpoints
- `GET /` - API information
- `GET /health` - Health check

## 🎨 Frontend Architecture

### Component Structure
- **Layout Components**: Header and main layout wrapper
- **User Components**: UserForm, UserList, UserDetail
- **Page Components**: UserListPage, AddUserPage, EditUserPage

### Custom Hooks
- **useUsers**: Manages user data with pagination and caching
- **useFormData**: Handles form reference data (companies, roles, apps)

### API Services
- **userService**: All user-related API operations
- **formDataService**: Reference data for forms

### Type Safety
- Full TypeScript support with proper type definitions
- API response types and form data types
- Component prop interfaces

## 🔒 Security Features

- **Input Validation**: Comprehensive form validation with React Hook Form
- **SQL Injection Protection**: SQLAlchemy ORM
- **CORS Configuration**: Proper cross-origin settings
- **Data Sanitization**: Pydantic schema validation
- **Environment Variables**: Secure configuration management
- **Type Safety**: TypeScript prevents runtime errors

## 🚀 Deployment

### Production Deployment
```bash
# Build and start production services
docker compose -f docker-compose.prod.yml up --build -d

# Or use the setup script
./setup.sh --production
```

### Environment Variables for Production
```bash
# Required for production
ENVIRONMENT=production
POSTGRES_PASSWORD=your_very_secure_password
LOG_LEVEL=warning

# Optional: External database
DATABASE_URL=postgresql://user:password@host:port/database
```

### Docker Commands
```bash
# View logs
docker compose logs -f

# Stop services
docker compose down

# Restart services
docker compose restart

# Update services
docker compose up --build -d

# Clean up (removes volumes)
docker compose down -v
```

## 🧪 Testing

### Frontend Testing
```bash
cd frontend
npm test
```

### Backend Testing
```bash
cd backend
pytest
```

### Integration Testing
```bash
# Start services
docker compose up -d

# Run tests against running services
# (Add your test commands here)
```

## 📊 Database Schema

The application uses a comprehensive database schema with the following main tables:

- **users** - User information and details
- **companies** - Company information and limits
- **roles** - Available roles in the system
- **applications** - Available applications
- **company_subscriptions** - Company access to applications
- **user_roles** - User role assignments
- **user_application_access** - User access to applications

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📝 License

This project is licensed under the MIT License.

## 🆘 Support

### Troubleshooting

#### Common Issues

**1. Port Already in Use**
```bash
# Check what's using the port
lsof -i :3000  # Linux/macOS
netstat -ano | findstr :3000  # Windows

# Stop conflicting services or change ports in .env
```

**2. Docker Permission Issues (Linux)**
```bash
# Add user to docker group
sudo usermod -aG docker $USER
# Log out and back in
```

**3. Database Connection Issues**
```bash
# Check if PostgreSQL is running
docker compose ps postgres

# View logs
docker compose logs postgres
```

**4. Frontend Not Loading**
```bash
# Check if frontend is running
docker compose ps frontend

# View logs
docker compose logs frontend
```

#### Getting Help

For support and questions:
- Create an issue in the repository
- Check the API documentation at http://localhost:8000/docs
- Review the code comments for implementation details
- Check the logs: `docker compose logs -f`

## 🔄 Changelog

### Version 1.2.0
- Migrated frontend to TypeScript for better type safety
- Updated React to version 18.2.0
- Enhanced component architecture with proper TypeScript interfaces
- Improved form validation with React Hook Form
- Added comprehensive error handling and user feedback
- Updated all dependencies to latest stable versions

### Version 1.1.0
- Added production Docker Compose configuration
- Improved setup scripts for cross-platform compatibility
- Added environment variable management
- Enhanced health checks and monitoring
- Improved nginx configuration for production
- Added Windows batch file support

### Version 1.0.0
- Initial release with user provisioning system
- React Router DOM integration
- Auto-seeding functionality
- Comprehensive API endpoints
- Responsive UI design 