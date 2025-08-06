import React from 'react';
import { X, User, Building, Shield, Monitor, Calendar, Mail, UserCheck } from 'lucide-react';
import { formatDate, formatUserName, getStatusColor, getUserTypeColor } from '../utils';
import { User as UserType } from '../types';

interface UserDetailProps {
  user: UserType | null;
  onClose: () => void;
}

const UserDetail: React.FC<UserDetailProps> = ({ user, onClose }) => {
  if (!user) return null;

  return (
    <div className="fixed inset-0 bg-gray-600 bg-opacity-50 overflow-y-auto h-full w-full z-50">
      <div className="relative top-20 mx-auto p-5 border w-11/12 md:w-3/4 lg:w-1/2 shadow-lg rounded-md bg-white">
        <div className="flex justify-between items-center mb-6">
          <div className="flex items-center">
            <User className="h-6 w-6 text-primary-600 mr-2" />
            <h2 className="text-xl font-semibold text-gray-900">User Details</h2>
          </div>
          <button
            onClick={onClose}
            className="text-gray-400 hover:text-gray-600"
          >
            <X className="h-6 w-6" />
          </button>
        </div>

        <div className="space-y-6">
          {/* Basic Information */}
          <div className="bg-gray-50 rounded-lg p-4">
            <h3 className="text-lg font-medium text-gray-900 mb-4">Basic Information</h3>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div>
                <label className="block text-sm font-medium text-gray-700">Email</label>
                <div className="flex items-center mt-1">
                  <Mail className="h-4 w-4 text-gray-400 mr-2" />
                  <span className="text-sm text-gray-900">{user.email}</span>
                </div>
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700">Username</label>
                <span className="text-sm text-gray-900">{user.username || 'N/A'}</span>
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700">Full Name</label>
                <span className="text-sm text-gray-900">{formatUserName(user)}</span>
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700">User Type</label>
                <span className={`inline-flex px-2 py-1 text-xs font-semibold rounded-full ${getUserTypeColor(user.user_type)}`}>
                  {user.user_type}
                </span>
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700">Status</label>
                <div className="flex items-center mt-1">
                  <UserCheck className={`h-4 w-4 mr-2 ${
                    user.is_active ? 'text-green-500' : 'text-red-500'
                  }`} />
                  <span className={`inline-flex px-2 py-1 text-xs font-semibold rounded-full ${getStatusColor(user.is_active)}`}>
                    {user.is_active ? 'Active' : 'Inactive'}
                  </span>
                </div>
              </div>
              {user.customer_reference && (
                <div>
                  <label className="block text-sm font-medium text-gray-700">Customer Reference</label>
                  <span className="text-sm text-gray-900">{user.customer_reference}</span>
                </div>
              )}
              <div>
                <label className="block text-sm font-medium text-gray-700">Created At</label>
                <div className="flex items-center mt-1">
                  <Calendar className="h-4 w-4 text-gray-400 mr-2" />
                  <span className="text-sm text-gray-900">
                    {formatDate(user.created_at)}
                  </span>
                </div>
              </div>
            </div>
          </div>

          {/* Company Information */}
          <div className="bg-gray-50 rounded-lg p-4">
            <h3 className="text-lg font-medium text-gray-900 mb-4">Company Information</h3>
            <div className="flex items-center">
              <Building className="h-5 w-5 text-gray-400 mr-2" />
              <div>
                <span className="text-sm font-medium text-gray-900">
                  {user.company?.name || 'N/A'}
                </span>
                {user.company && (
                  <div className="text-sm text-gray-500">
                    Type: {user.company.company_type} | Max Users: {user.company.max_users}
                  </div>
                )}
              </div>
            </div>
          </div>

          {/* Roles */}
          <div className="bg-gray-50 rounded-lg p-4">
            <h3 className="text-lg font-medium text-gray-900 mb-4">Roles</h3>
            <div className="flex items-center mb-2">
              <Shield className="h-5 w-5 text-gray-400 mr-2" />
              <span className="text-sm font-medium text-gray-900">
                {user.roles?.length || 0} roles assigned
              </span>
            </div>
            {user.roles && user.roles.length > 0 ? (
              <div className="space-y-2">
                {user.roles.map((role) => (
                  <div key={role.id} className="flex items-center justify-between bg-white rounded-md p-3 border">
                    <div>
                      <span className="text-sm font-medium text-gray-900">{role.role_name}</span>
                      {role.description && (
                        <p className="text-sm text-gray-500 mt-1">{role.description}</p>
                      )}
                    </div>
                  </div>
                ))}
              </div>
            ) : (
              <p className="text-sm text-gray-500">No roles assigned</p>
            )}
          </div>

          {/* Applications */}
          <div className="bg-gray-50 rounded-lg p-4">
            <h3 className="text-lg font-medium text-gray-900 mb-4">Applications</h3>
            <div className="flex items-center mb-2">
              <Monitor className="h-5 w-5 text-gray-400 mr-2" />
              <span className="text-sm font-medium text-gray-900">
                {user.application_access?.length || 0} applications accessible
              </span>
            </div>
            {user.application_access && user.application_access.length > 0 ? (
              <div className="space-y-2">
                {user.application_access.map((access) => (
                  <div key={access.id} className="flex items-center justify-between bg-white rounded-md p-3 border">
                    <div>
                      <span className="text-sm font-medium text-gray-900">{access.application_name}</span>
                      <p className="text-sm text-gray-500 mt-1">Code: {access.application_code}</p>
                    </div>
                    <div className="flex items-center">
                      <span className={`inline-flex px-2 py-1 text-xs font-semibold rounded-full ${
                        access.is_active ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'
                      }`}>
                        {access.is_active ? 'Active' : 'Inactive'}
                      </span>
                    </div>
                  </div>
                ))}
              </div>
            ) : (
              <p className="text-sm text-gray-500">No applications accessible</p>
            )}
          </div>

          {/* Expiry Information */}
          {user.expiry_date && (
            <div className="bg-gray-50 rounded-lg p-4">
              <h3 className="text-lg font-medium text-gray-900 mb-4">Expiry Information</h3>
              <div className="flex items-center">
                <Calendar className="h-5 w-5 text-gray-400 mr-2" />
                <span className="text-sm text-gray-900">
                  Expires on: {formatDate(user.expiry_date)}
                </span>
              </div>
            </div>
          )}
        </div>

        <div className="mt-6 flex justify-end">
          <button
            onClick={onClose}
            className="px-4 py-2 bg-gray-300 text-gray-700 rounded-md hover:bg-gray-400 focus:outline-none focus:ring-2 focus:ring-gray-500"
          >
            Close
          </button>
        </div>
      </div>
    </div>
  );
};

export default UserDetail; 