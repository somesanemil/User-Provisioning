import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useUsers } from '../../hooks';
import { userService } from '../../services/api';
import UserList from '../../components/UserList';
import UserDetail from '../../components/UserDetail';
import toast from 'react-hot-toast';
import { User } from '../../types';

const UserListPage: React.FC = () => {
  const [currentPage, setCurrentPage] = useState(1);
  const [pageSize, setPageSize] = useState(10);
  const [viewingUser, setViewingUser] = useState<User | null>(null);
  const navigate = useNavigate();

  const { users, loading, error, totalUsers, totalPages, refreshUsers } = useUsers(currentPage, pageSize);

  const handleViewUser = (user: User) => {
    setViewingUser(user);
  };

  const handleEditClick = (user: User) => {
    const formattedUser = {
      id: user.id,
      email: user.email,
      fname: user.fname,
      lname: user.lname,
      username: user.username,
      company_id: user.company_id,
      is_active: user.is_active,
      expiry_date: user.expiry_date,
      user_type: user.user_type,
      customer_reference: user.customer_reference,
      role_ids: user.roles ? user.roles.map(role => role.id) : [],
      application_ids: user.application_access ? user.application_access.map(app => app.application_id) : []
    };
    navigate(`/users/edit/${user.id}`, { state: { user: formattedUser } });
  };

  const handleDeleteUser = async (userId: number) => {
    try {
      await userService.deleteUser(userId);
      toast.success('User deleted successfully!');
      refreshUsers();
    } catch (error: any) {
      toast.error('Failed to delete user');
      console.error('Error deleting user:', error);
    }
  };

  const handlePageChange = (newPage: number) => {
    if (newPage >= 1 && newPage <= totalPages) {
      setCurrentPage(newPage);
    }
  };

  const handlePageSizeChange = (newPageSize: number) => {
    setPageSize(newPageSize);
    setCurrentPage(1); // Reset to first page when changing page size
  };

  return (
    <>
      <UserList
        users={users}
        loading={loading}
        error={error}
        currentPage={currentPage}
        pageSize={pageSize}
        totalUsers={totalUsers}
        totalPages={totalPages}
        onEdit={handleEditClick}
        onDelete={handleDeleteUser}
        onView={handleViewUser}
        onPageChange={handlePageChange}
        onPageSizeChange={handlePageSizeChange}
      />
      {viewingUser && (
        <UserDetail
          user={viewingUser}
          onClose={() => setViewingUser(null)}
        />
      )}
    </>
  );
};

export default UserListPage; 