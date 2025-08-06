import React from 'react';
import { BrowserRouter as Router, Routes, Route, useNavigate } from 'react-router-dom';
import { Layout } from './components/layout';
import { UserListPage, AddUserPage, EditUserPage } from './pages/users';

// Redirect Component
const RedirectToUsers: React.FC = () => {
  const navigate = useNavigate();
  
  React.useEffect(() => {
    navigate('/users', { replace: true });
  }, [navigate]);
  
  return (
    <div className="flex justify-center items-center h-64">
      <div className="text-center">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600 mx-auto mb-4"></div>
        <p className="text-gray-600">Redirecting to users...</p>
      </div>
    </div>
  );
};

// Main App Component
const App: React.FC = () => {
  return (
    <Layout>
      <Routes>
        <Route path="/" element={<RedirectToUsers />} />
        <Route path="/users" element={<UserListPage />} />
        <Route path="/users/add" element={<AddUserPage />} />
        <Route path="/users/edit/:id" element={<EditUserPage />} />
      </Routes>
    </Layout>
  );
};

// Wrapper component to provide Router context
const AppWrapper: React.FC = () => {
  return (
    <Router>
      <App />
    </Router>
  );
};

export default AppWrapper; 