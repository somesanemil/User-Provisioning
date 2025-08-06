import { useState, useEffect, useCallback, useRef } from 'react';
import { userService } from '../services/api';
import { User, UsersResponse } from '../types';

export const useUsers = (currentPage = 1, pageSize = 10) => {
  const [users, setUsers] = useState<User[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [totalUsers, setTotalUsers] = useState(0);
  const [totalPages, setTotalPages] = useState(0);
  
  const isMountedRef = useRef(true);
  const requestCacheRef = useRef(new Map<string, Promise<void>>());

  const fetchUsers = useCallback(async () => {
    if (!isMountedRef.current) return;
    
    const cacheKey = `${currentPage}-${pageSize}`;
    
    // Check if there's already a request in progress for this key
    if (requestCacheRef.current.has(cacheKey)) {
      return requestCacheRef.current.get(cacheKey);
    }
    
    // Create a new request promise
    const requestPromise = (async () => {
      try {
        setLoading(true);
        setError(null);
        
        const skip = (currentPage - 1) * pageSize;
        const data: UsersResponse = await userService.getUsers(skip, pageSize);
        
        if (isMountedRef.current) {
          setUsers(data.users);
          setTotalUsers(data.pagination.total);
          setTotalPages(data.pagination.total_pages);
        }
      } catch (err: any) {
        if (isMountedRef.current) {
          setError('Failed to fetch users');
          console.error('Error fetching users:', err);
        }
      } finally {
        if (isMountedRef.current) {
          setLoading(false);
        }
        // Remove from cache after completion
        requestCacheRef.current.delete(cacheKey);
      }
    })();
    
    // Store the promise in cache
    requestCacheRef.current.set(cacheKey, requestPromise);
    
    return requestPromise;
  }, [currentPage, pageSize]);

  useEffect(() => {
    isMountedRef.current = true;
    fetchUsers();
    
    return () => {
      isMountedRef.current = false;
      // Clear any pending requests on unmount
      requestCacheRef.current.clear();
    };
  }, [fetchUsers]);

  const refreshUsers = useCallback(() => {
    return fetchUsers();
  }, [fetchUsers]);

  return {
    users,
    loading,
    error,
    totalUsers,
    totalPages,
    refreshUsers
  };
}; 