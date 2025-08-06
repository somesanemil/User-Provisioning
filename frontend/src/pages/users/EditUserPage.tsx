import React, { useState, useEffect } from 'react';
import { useNavigate, useLocation } from 'react-router-dom';
import { userService } from '../../services/api';
import UserForm from '../../components/UserForm';
import toast from 'react-hot-toast';
import { User, UserFormData } from '../../types';

interface LocationState {
  user?: User & { role_ids?: number[]; application_ids?: number[] };
}

const EditUserPage: React.FC = () => {
  const [user, setUser] = useState<(User & { role_ids?: number[]; application_ids?: number[] }) | null>(null);
  const [loading, setLoading] = useState(true);
  const navigate = useNavigate();
  const location = useLocation();

  useEffect(() => {
    const userId = location.pathname.split('/').pop();
    
    if (location.state?.user) {
      setUser(location.state.user);
      setLoading(false);
    } else {
      const fetchUser = async () => {
        try {
          const userData = await userService.getUserById(userId!);
          const formattedUser = {
            id: userData.id,
            email: userData.email,
            fname: userData.fname,
            lname: userData.lname,
            username: userData.username,
            company_id: userData.company_id,
            is_active: userData.is_active,
            expiry_date: userData.expiry_date,
            user_type: userData.user_type,
            customer_reference: userData.customer_reference,
            created_at: userData.created_at,
            company: userData.company,
            roles: userData.roles,
            application_access: userData.application_access,
            role_ids: userData.roles ? userData.roles.map(role => role.id) : [],
            application_ids: userData.application_access ? userData.application_access.map(app => app.application_id) : []
          };
          setUser(formattedUser);
        } catch (error: any) {
          toast.error('Failed to load user data');
          navigate('/users');
        } finally {
          setLoading(false);
        }
      };
      fetchUser();
    }
  }, [location, navigate]);

  const handleEditUser = async (userData: UserFormData): Promise<void> => {
    try {
      await userService.updateUser(user!.id, userData);
      toast.success('User updated successfully!');
      navigate('/users');
    } catch (error: any) {
      toast.error(error.message);
      throw error;
    }
  };

  if (loading) {
    return (
      <div className="flex justify-center items-center h-64">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
      </div>
    );
  }

  if (!user) {
    return null;
  }

  return (
    <UserForm
      onSubmit={handleEditUser}
      initialData={user}
      mode="edit"
    />
  );
};

export default EditUserPage; 