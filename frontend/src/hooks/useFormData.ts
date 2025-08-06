import { useState, useEffect, useRef } from 'react';
import { formDataService } from '../services/api';
import { Company, Role, Application } from '../types';

interface FormData {
  companies: Company[];
  roles: Role[];
  applications: Application[];
}

// Global request cache to prevent duplicate API calls
const requestCache = new Map<string, Promise<FormData>>();

export const useFormData = () => {
  const [companies, setCompanies] = useState<Company[]>([]);
  const [roles, setRoles] = useState<Role[]>([]);
  const [applications, setApplications] = useState<Application[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const isMountedRef = useRef(true);

  useEffect(() => {
    const fetchData = async () => {
      const cacheKey = 'form-data';
      
      // Check if request is already in progress
      if (requestCache.has(cacheKey)) {
        try {
          const cachedData = await requestCache.get(cacheKey)!;
          if (isMountedRef.current) {
            setCompanies(cachedData.companies);
            setRoles(cachedData.roles);
            setApplications(cachedData.applications);
            setLoading(false);
          }
        } catch (error: any) {
          if (isMountedRef.current) {
            setError('Failed to fetch form data');
            setLoading(false);
          }
        }
        return;
      }
      
      // Create new request promise
      const requestPromise = (async () => {
        try {
          setLoading(true);
          setError(null);
          
          const data: FormData = await formDataService.getFormData();

          if (isMountedRef.current) {
            setCompanies(data.companies);
            setRoles(data.roles);
            setApplications(data.applications);
            setLoading(false);
          }
          
          return data;
        } catch (error: any) {
          if (isMountedRef.current) {
            setError('Failed to fetch form data');
            setLoading(false);
          }
          throw error;
        } finally {
          // Remove from cache after completion
          requestCache.delete(cacheKey);
        }
      })();
      
      // Store promise in cache
      requestCache.set(cacheKey, requestPromise);
      
      return requestPromise;
    };

    fetchData();
    
    return () => {
      isMountedRef.current = false;
    };
  }, []);

  return {
    companies,
    roles,
    applications,
    loading,
    error
  };
}; 