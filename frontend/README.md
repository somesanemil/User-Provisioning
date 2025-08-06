# User Provisioning System - Frontend

A modern React TypeScript frontend application for managing user provisioning with a clean, scalable architecture.

## 🚀 Features

- **User Management**: Create, read, update, and delete users
- **Form Validation**: Comprehensive client-side validation with React Hook Form
- **Real-time Feedback**: Toast notifications for user actions
- **Responsive Design**: Modern UI built with Tailwind CSS
- **Type Safety**: Full TypeScript support with proper type definitions
- **API Integration**: Centralized API services with error handling
- **Data Caching**: Intelligent caching for form data and user lists

## 📁 Project Structure

```
src/
├── components/          # Reusable UI components
│   ├── layout/         # Layout components (Header, Layout)
│   │   ├── Header.tsx
│   │   ├── Layout.tsx
│   │   └── index.ts
│   ├── UserForm.tsx    # User creation/editing form
│   ├── UserList.tsx    # User list display component
│   └── UserDetail.tsx  # User detail modal component
├── pages/              # Page-level components
│   └── users/          # User-related pages
│       ├── UserListPage.tsx
│       ├── AddUserPage.tsx
│       ├── EditUserPage.tsx
│       └── index.ts
├── hooks/              # Custom React hooks
│   ├── useUsers.ts     # User data management with pagination
│   ├── useFormData.ts  # Form data (companies, roles, apps) with caching
│   └── index.ts
├── services/           # API service layer
│   └── api/           # API service classes
│       ├── userService.ts
│       ├── formDataService.ts
│       └── index.ts
├── utils/              # Utility functions
│   ├── validation.ts  # Form validation utilities
│   ├── formatting.ts  # Data formatting utilities
│   └── index.ts
├── types/              # TypeScript type definitions
│   ├── api.ts         # API response types
│   └── index.ts
├── App.tsx            # Main application component with routing
├── index.tsx          # Application entry point
└── index.css          # Global styles
```

## 🛠️ Tech Stack

- **React 18.2.0** - UI library
- **TypeScript 4.9.5** - Type safety
- **React Router DOM 6.8.0** - Client-side routing
- **React Hook Form 7.47.0** - Form management and validation
- **React Hot Toast 2.4.1** - Toast notifications
- **Lucide React 0.294.0** - Icon library
- **Tailwind CSS 3.3.0** - Utility-first CSS framework

## 🚀 Getting Started

### Prerequisites

- Node.js (v16 or higher)
- npm or yarn

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Start development server**
   ```bash
   npm start
   ```

4. **Open your browser**
   Navigate to `http://localhost:3000`

### Available Scripts

- `npm start` - Start development server
- `npm build` - Build for production
- `npm test` - Run tests
- `npm run eject` - Eject from Create React App

## 📖 Usage Examples

### Using the User Service

```typescript
import { userService } from '../services/api';

// Get users with pagination
const users = await userService.getUsers(0, 10);

// Create a new user
const newUser = await userService.createUser(userData);

// Update an existing user
const updatedUser = await userService.updateUser(userId, userData);

// Delete a user
await userService.deleteUser(userId);
```

### Using Custom Hooks

```typescript
import { useUsers } from '../hooks';

const MyComponent = () => {
  const { users, loading, error, totalUsers, refreshUsers } = useUsers(1, 10);
  
  if (loading) return <div>Loading...</div>;
  if (error) return <div>Error: {error}</div>;
  
  return (
    <div>
      {users.map(user => <UserCard key={user.id} user={user} />)}
    </div>
  );
};
```

### Using Form Data Hook

```typescript
import { useFormData } from '../hooks';

const FormComponent = () => {
  const { companies, roles, applications, loading, error } = useFormData();
  
  if (loading) return <div>Loading form data...</div>;
  
  return (
    <select>
      {companies.map(company => (
        <option key={company.id} value={company.id}>
          {company.name}
        </option>
      ))}
    </select>
  );
};
```

### Using Utility Functions

```typescript
import { formatUserName, getStatusColor, emailValidation } from '../utils';

// Format user name
const displayName = formatUserName(user);

// Get status styling
const statusClass = getStatusColor(user.is_active);

// Use validation in forms
<input {...register('email', emailValidation)} />
```

## 🎨 Component Architecture

### Layout Components

- **Layout.tsx**: Main application layout wrapper
- **Header.tsx**: Navigation header with user actions

### User Components

- **UserForm.tsx**: Comprehensive form for creating/editing users
  - Supports both add and edit modes
  - Real-time validation
  - Role and application selection
  - Company selection

- **UserList.tsx**: User list display with pagination
  - User cards with key information
  - Status indicators
  - Action buttons (edit, delete)

- **UserDetail.tsx**: Modal for detailed user information
  - Complete user profile view
  - Associated roles and applications
  - Account status and dates

### Page Components

- **UserListPage.tsx**: Main users listing page
- **AddUserPage.tsx**: User creation page
- **EditUserPage.tsx**: User editing page

## 🔧 API Integration

### User Service (`userService.ts`)

Handles all user-related API operations:

- `getUsers(skip, limit)` - Fetch users with pagination
- `getUserById(id)` - Fetch single user
- `createUser(userData)` - Create new user
- `updateUser(id, userData)` - Update existing user
- `deleteUser(id)` - Delete user

### Form Data Service (`formDataService.ts`)

Manages reference data for forms:

- `getCompanies()` - Fetch company list
- `getRoles()` - Fetch role list
- `getApplications()` - Fetch application list
- `getFormData()` - Fetch all form data at once

## 🎯 Key Features

### Form Validation

Comprehensive validation using React Hook Form:

```typescript
export const emailValidation = {
  required: 'Email is required',
  pattern: {
    value: /^[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}$/i,
    message: 'Please enter a valid email address'
  }
};
```

### Data Formatting

Consistent data formatting across the application:

```typescript
export const formatUserName = (user: User): string => {
  if (user.fname && user.lname) {
    return `${user.fname} ${user.lname}`;
  }
  return user.username || user.email || 'N/A';
};
```

### Error Handling

Centralized error handling with user-friendly messages:

```typescript
try {
  await userService.createUser(userData);
  toast.success('User added successfully!');
} catch (error: any) {
  toast.error(error.message);
}
```

## 🔒 Environment Variables

Create a `.env` file in the root directory:

```env
REACT_APP_API_BASE_URL=http://localhost:8000/api/v1
```

## 🧪 Testing

Run tests with:

```bash
npm test
```

## 📦 Building for Production

```bash
npm run build
```

This creates an optimized production build in the `build/` folder.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

## 🆘 Support

For support and questions, please open an issue in the repository. 