import React from 'react';
import { useNavigate } from 'react-router-dom';
import { Plus, ArrowLeft } from 'lucide-react';

interface HeaderProps {
  currentView: 'list' | 'form';
}

const Header: React.FC<HeaderProps> = ({ currentView }) => {
  const navigate = useNavigate();
  
  return (
    <header className="bg-white shadow">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between items-center py-6">
          <div className="flex items-center">
            {currentView === 'form' && (
              <button
                onClick={() => navigate('/users')}
                className="flex items-center mr-4 px-3 py-2 text-gray-600 hover:text-gray-900 focus:outline-none"
              >
                <ArrowLeft className="h-4 w-4 mr-1" />
                Back
              </button>
            )}
            <h1 className="text-2xl font-bold text-gray-900">
              User Provisioning System
            </h1>
          </div>
          {currentView === 'list' && (
            <div className="flex items-center space-x-4">
              <button
                onClick={() => navigate('/users/add')}
                className="flex items-center px-4 py-2 bg-primary-600 text-white rounded-md hover:bg-primary-700 focus:outline-none focus:ring-2 focus:ring-primary-500"
              >
                <Plus className="h-4 w-4 mr-2" />
                Add User
              </button>
            </div>
          )}
        </div>
      </div>
    </header>
  );
};

export default Header; 