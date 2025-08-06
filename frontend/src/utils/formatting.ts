import { User, Company, Application } from '../types';

export const formatDate = (dateString: string | null | undefined): string => {
  if (!dateString) return 'N/A';
  return new Date(dateString).toLocaleDateString();
};

export const formatUserName = (user: User): string => {
  if (user.fname && user.lname) {
    return `${user.fname} ${user.lname}`;
  }
  return user.username || user.email || 'N/A';
};

export const formatUserInitials = (user: User): string => {
  if (user.fname) {
    return user.fname[0].toUpperCase();
  }
  if (user.email) {
    return user.email[0].toUpperCase();
  }
  return '?';
};

export const getStatusColor = (isActive: boolean): string => {
  return isActive 
    ? 'bg-green-100 text-green-800' 
    : 'bg-red-100 text-red-800';
};

export const getUserTypeColor = (userType: string): string => {
  return userType === 'EMPLOYEE' 
    ? 'bg-blue-100 text-blue-800' 
    : 'bg-green-100 text-green-800';
}; 