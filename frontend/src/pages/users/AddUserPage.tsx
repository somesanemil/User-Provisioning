import React from 'react';
import { useNavigate } from 'react-router-dom';
import { userService } from '../../services/api';
import UserForm from '../../components/UserForm';
import toast from 'react-hot-toast';
import { UserFormData } from '../../types';

const AddUserPage: React.FC = () => {
  const navigate = useNavigate();

  const handleAddUser = async (userData: UserFormData): Promise<void> => {
    try {
      await userService.createUser(userData);
      toast.success('User added successfully!');
      navigate('/users');
    } catch (error: any) {
      toast.error(error.message);
      throw error;
    }
  };

  return (
    <UserForm
      onSubmit={handleAddUser}
      mode="add"
    />
  );
};

export default AddUserPage; 