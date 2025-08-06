import React, { useState, useEffect } from 'react';
import { useForm } from 'react-hook-form';
import { UserPlus, User, Building, Shield, Monitor } from 'lucide-react';
import { useFormData } from '../hooks';
import { emailValidation, usernameValidation, companyValidation } from '../utils';
import { UserFormData, User as UserType } from '../types';

interface UserFormProps {
  onSubmit: (data: UserFormData) => Promise<void>;
  initialData?: (UserType & { role_ids?: number[]; application_ids?: number[] }) | null;
  mode?: 'add' | 'edit';
}

interface FormData {
  email: string;
  fname?: string;
  lname?: string;
  username?: string;
  company_id: string;
  is_active: boolean;
  user_type: string;
  role_ids: number[];
  application_ids: number[];
}

const UserForm: React.FC<UserFormProps> = ({ onSubmit, initialData = null, mode = 'add' }) => {
  const [loading, setLoading] = useState(false);
  const [selectedRoles, setSelectedRoles] = useState<number[]>([]);
  const [selectedApplications, setSelectedApplications] = useState<number[]>([]);
  
  const { companies, roles, applications, loading: formDataLoading, error: formDataError } = useFormData();

  const {
    register,
    handleSubmit,
    formState: { errors },
    reset,
    setValue,
  } = useForm<FormData>({
    defaultValues: initialData ? {
      email: initialData.email,
      fname: initialData.fname || '',
      lname: initialData.lname || '',
      username: initialData.username || '',
      company_id: String(initialData.company_id),
      is_active: initialData.is_active,
      user_type: initialData.user_type,
      role_ids: initialData.role_ids || [],
      application_ids: initialData.application_ids || [],
    } : {
      email: '',
      fname: '',
      lname: '',
      username: '',
      company_id: '',
      is_active: true,
      user_type: 'EMPLOYEE',
      role_ids: [],
      application_ids: [],
    },
  });

  // Reset form when initialData changes (for edit mode)
  useEffect(() => {
    if (initialData) {
      const formData: FormData = {
        email: initialData.email,
        fname: initialData.fname || '',
        lname: initialData.lname || '',
        username: initialData.username || '',
        company_id: String(initialData.company_id),
        is_active: initialData.is_active,
        user_type: initialData.user_type,
        role_ids: initialData.role_ids || [],
        application_ids: initialData.application_ids || []
      };
      reset(formData);
      setSelectedRoles(initialData.role_ids || []);
      setSelectedApplications(initialData.application_ids || []);
    } else {
      setSelectedRoles([]);
      setSelectedApplications([]);
    }
  }, [initialData, reset]);

  // Sync form when form data loads
  useEffect(() => {
    if (initialData && companies.length > 0) {
      const formData: FormData = {
        email: initialData.email,
        fname: initialData.fname || '',
        lname: initialData.lname || '',
        username: initialData.username || '',
        company_id: String(initialData.company_id),
        is_active: initialData.is_active,
        user_type: initialData.user_type,
        role_ids: initialData.role_ids || [],
        application_ids: initialData.application_ids || []
      };
      reset(formData);
      setSelectedRoles(initialData.role_ids || []);
      setSelectedApplications(initialData.application_ids || []);
      setValue('company_id', String(initialData.company_id));
    }
  }, [initialData, companies, reset, setValue]);

  const onSubmitForm = async (data: FormData) => {
    setLoading(true);
    try {
      const formData: UserFormData = {
        email: data.email,
        fname: data.fname,
        lname: data.lname,
        username: data.username,
        company_id: Number(data.company_id), // Convert back to number for API
        is_active: data.is_active,
        user_type: data.user_type,
        role_ids: selectedRoles,
        application_ids: selectedApplications
      };
      await onSubmit(formData);
      if (mode === 'add') {
        reset();
        setSelectedRoles([]);
        setSelectedApplications([]);
      }
    } catch (error) {
      console.error('Error submitting form:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <form onSubmit={handleSubmit(onSubmitForm)} className="space-y-6">
      <div className="bg-white shadow rounded-lg p-6">
        <div className="flex items-center mb-6">
          {mode === 'add' ? (
            <UserPlus className="h-6 w-6 text-primary-600 mr-2" />
          ) : (
            <User className="h-6 w-6 text-primary-600 mr-2" />
          )}
          <h2 className="text-xl font-semibold text-gray-900">
            {mode === 'add' ? 'Add New User' : 'Modify User'}
          </h2>
        </div>

        {formDataLoading && (
          <div className="mb-4 p-4 bg-blue-50 border border-blue-200 rounded-md">
            <p className="text-blue-800">Loading form data...</p>
          </div>
        )}

        {formDataError && (
          <div className="mb-4 p-4 bg-red-50 border border-red-200 rounded-md">
            <p className="text-red-800">{formDataError}</p>
          </div>
        )}

        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {/* Email */}
          <div>
            <label htmlFor="email" className="block text-sm font-medium text-gray-700 mb-2">
              Email *
            </label>
            <input
              type="email"
              id="email"
              {...register('email', emailValidation)}
              className={`w-full px-3 py-2 border rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500 ${
                errors.email ? 'border-red-300' : 'border-gray-300'
              }`}
              placeholder="user@example.com"
            />
            {errors.email && (
              <p className="mt-1 text-sm text-red-600">{errors.email.message}</p>
            )}
          </div>

          {/* Username */}
          <div>
            <label htmlFor="username" className="block text-sm font-medium text-gray-700 mb-2">
              Username
            </label>
            <input
              type="text"
              id="username"
              {...register('username', usernameValidation)}
              className={`w-full px-3 py-2 border rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500 ${
                errors.username ? 'border-red-300' : 'border-gray-300'
              }`}
              placeholder="username"
            />
            {errors.username && (
              <p className="mt-1 text-sm text-red-600">{errors.username.message}</p>
            )}
          </div>

          {/* First Name */}
          <div>
            <label htmlFor="fname" className="block text-sm font-medium text-gray-700 mb-2">
              First Name
            </label>
            <input
              type="text"
              id="fname"
              {...register('fname')}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500"
              placeholder="John"
            />
          </div>

          {/* Last Name */}
          <div>
            <label htmlFor="lname" className="block text-sm font-medium text-gray-700 mb-2">
              Last Name
            </label>
            <input
              type="text"
              id="lname"
              {...register('lname')}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500"
              placeholder="Doe"
            />
          </div>

          {/* Company */}
          <div>
            <label htmlFor="company_id" className="block text-sm font-medium text-gray-700 mb-2">
              Company *
            </label>
            <div className="relative">
              <Building className="absolute left-3 top-2.5 h-5 w-5 text-gray-400" />
              <select
                id="company_id"
                {...register('company_id', { required: 'Company is required' })}
                className={`w-full pl-10 pr-3 py-2 border rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500 ${
                  errors.company_id ? 'border-red-300' : 'border-gray-300'
                }`}
              >
                <option value="">Select a company</option>
                {companies.map((company) => (
                  <option key={company.id} value={company.id}>
                    {company.name}
                  </option>
                ))}
              </select>
            </div>
            {errors.company_id && (
              <p className="mt-1 text-sm text-red-600">{errors.company_id.message}</p>
            )}
          </div>

          {/* User Type */}
          <div>
            <label htmlFor="user_type" className="block text-sm font-medium text-gray-700 mb-2">
              User Type *
            </label>
            <select
              id="user_type"
              {...register('user_type')}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500"
            >
              <option value="EMPLOYEE">Employee</option>
              <option value="CUSTOMER">Customer</option>
            </select>
          </div>
        </div>

        {/* Active Status */}
        <div className="mt-6">
          <div className="flex items-center">
            <input
              type="checkbox"
              id="is_active"
              {...register('is_active')}
              className="h-4 w-4 text-primary-600 focus:ring-primary-500 border-gray-300 rounded"
            />
            <label htmlFor="is_active" className="ml-2 block text-sm text-gray-900">
              User is active
            </label>
          </div>
        </div>

        {/* Roles Section */}
        <div className="mt-8">
          <div className="flex items-center mb-4">
            <Shield className="h-5 w-5 text-primary-600 mr-2" />
            <h3 className="text-lg font-medium text-gray-900">Roles</h3>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
            {roles.map((role) => (
              <div key={role.id} className="flex items-center">
                <input
                  type="checkbox"
                  id={`role-${role.id}`}
                  checked={selectedRoles.includes(role.id)}
                  onChange={(e) => {
                    if (e.target.checked) {
                      setSelectedRoles([...selectedRoles, role.id]);
                    } else {
                      setSelectedRoles(selectedRoles.filter(id => id !== role.id));
                    }
                  }}
                  className="h-4 w-4 text-primary-600 focus:ring-primary-500 border-gray-300 rounded"
                />
                <label htmlFor={`role-${role.id}`} className="ml-2 block text-sm text-gray-900">
                  {role.role_name}
                </label>
              </div>
            ))}
          </div>
        </div>

        {/* Applications Section */}
        <div className="mt-8">
          <div className="flex items-center mb-4">
            <Monitor className="h-5 w-5 text-primary-600 mr-2" />
            <h3 className="text-lg font-medium text-gray-900">Applications</h3>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
            {applications.map((app) => (
              <div key={app.id} className="flex items-center">
                <input
                  type="checkbox"
                  id={`app-${app.id}`}
                  checked={selectedApplications.includes(app.id)}
                  onChange={(e) => {
                    if (e.target.checked) {
                      setSelectedApplications([...selectedApplications, app.id]);
                    } else {
                      setSelectedApplications(selectedApplications.filter(id => id !== app.id));
                    }
                  }}
                  className="h-4 w-4 text-primary-600 focus:ring-primary-500 border-gray-300 rounded"
                />
                <label htmlFor={`app-${app.id}`} className="ml-2 block text-sm text-gray-900">
                  {app.name}
                </label>
              </div>
            ))}
          </div>
        </div>

        {/* Submit Button */}
        <div className="mt-8 flex justify-end">
          <button
            type="submit"
            disabled={loading || formDataLoading}
            className="px-6 py-2 bg-primary-600 text-white rounded-md hover:bg-primary-700 focus:outline-none focus:ring-2 focus:ring-primary-500 disabled:opacity-50 disabled:cursor-not-allowed"
          >
            {loading ? 'Saving...' : mode === 'add' ? 'Add User' : 'Update User'}
          </button>
        </div>
      </div>
    </form>
  );
};

export default UserForm; 