export interface User {
  id: number;
  email: string;
  fname?: string;
  lname?: string;
  username?: string;
  company_id: number;
  is_active: boolean;
  user_type: string; // EMPLOYEE/CUSTOMER
  customer_reference?: string;
  created_at: string;
  expiry_date?: string;
  company?: Company;
  roles?: Role[];
  application_access?: ApplicationAccess[];
}

export interface Company {
  id: number;
  name: string;
  company_type: string;
  max_users: number;
}

export interface Role {
  id: number;
  role_name: string;
  description?: string;
}

export interface Application {
  id: number;
  name: string;
  code: string;
  description?: string;
}

export interface ApplicationAccess {
  id: number;
  application_id: number;
  application_name: string;
  application_code: string;
  is_active: boolean;
  granted_at: string;
}

export interface PaginationInfo {
  total: number;
  total_pages: number;
  current_page: number;
  page_size: number;
}

export interface UsersResponse {
  users: User[];
  pagination: PaginationInfo;
}

export interface UserFormData {
  email: string;
  fname?: string;
  lname?: string;
  username?: string;
  company_id: number;
  is_active: boolean;
  user_type: string;
  role_ids: number[];
  application_ids: number[];
} 