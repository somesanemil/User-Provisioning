import { Company, Role, Application } from '../../types';

const API_BASE_URL = 'http://localhost:8000/api/v1';

interface FormDataResponse {
  companies: Company[];
  roles: Role[];
  applications: Application[];
}

class FormDataService {
  async getCompanies(): Promise<Company[]> {
    try {
      const response = await fetch(`${API_BASE_URL}/companies/`);
      if (!response.ok) {
        throw new Error('Failed to fetch companies');
      }
      return await response.json();
    } catch (error) {
      console.error('Error fetching companies:', error);
      throw error;
    }
  }

  async getRoles(): Promise<Role[]> {
    try {
      const response = await fetch(`${API_BASE_URL}/roles/`);
      if (!response.ok) {
        throw new Error('Failed to fetch roles');
      }
      return await response.json();
    } catch (error) {
      console.error('Error fetching roles:', error);
      throw error;
    }
  }

  async getApplications(): Promise<Application[]> {
    try {
      const response = await fetch(`${API_BASE_URL}/applications/`);
      if (!response.ok) {
        throw new Error('Failed to fetch applications');
      }
      return await response.json();
    } catch (error) {
      console.error('Error fetching applications:', error);
      throw error;
    }
  }

  async getFormData(): Promise<FormDataResponse> {
    try {
      const [companiesRes, rolesRes, applicationsRes] = await Promise.all([
        this.getCompanies(),
        this.getRoles(),
        this.getApplications(),
      ]);

      return {
        companies: companiesRes,
        roles: rolesRes,
        applications: applicationsRes
      };
    } catch (error) {
      console.error('Error fetching form data:', error);
      throw error;
    }
  }
}

export default new FormDataService(); 