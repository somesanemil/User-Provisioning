import React from 'react';
import { useLocation } from 'react-router-dom';
import Header from './Header';
import { Toaster } from 'react-hot-toast';

interface LayoutProps {
  children: React.ReactNode;
}

const Layout: React.FC<LayoutProps> = ({ children }) => {
  const location = useLocation();
  const currentView = location.pathname === '/users' ? 'list' : 'form';

  return (
    <div className="min-h-screen bg-gray-100">
      <Toaster position="top-right" />
      
      <Header currentView={currentView} />

      <main className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
        <div className="px-4 py-6 sm:px-0">
          {children}
        </div>
      </main>
    </div>
  );
};

export default Layout; 