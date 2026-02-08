'use client'

import { useState, useEffect } from 'react';
import { removeAccessToken } from '@/lib/auth-client';

interface UserSession {
  user: {
    id: string;
    email?: string;
    name?: string;
  };
}

// Helper function to get user data from JWT token
const getUserFromToken = (): UserSession | null => {
  if (typeof window !== 'undefined') {
    const token = localStorage.getItem('access_token');
    if (token) {
      try {
        // Decode JWT token to get user info
        const base64Url = token.split('.')[1];
        const base64 = base64Url.replace(/-/g, '+').replace(/_/g, '/');
        const jsonPayload = decodeURIComponent(atob(base64).split('').map(function(c) {
          return '%' + ('00' + c.charCodeAt(0).toString(16)).slice(-2);
        }).join(''));

        const decoded = JSON.parse(jsonPayload);
        return {
          user: {
            id: decoded.sub || decoded.user_id || '',
            email: decoded.email,
            name: decoded.name || decoded.username
          }
        };
      } catch (error) {
        console.error('Error decoding token:', error);
        return null;
      }
    }
  }
  return null;
};

export default function Sidebar() {
  const [session, setSession] = useState<UserSession | null>(null);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    const userData = getUserFromToken();
    setSession(userData);
    setIsLoading(false);
  }, []);

  const handleSignOut = async () => {
    try {
      // Remove the access token from localStorage
      removeAccessToken();

      // Redirect to login page
      window.location.href = '/login';
    } catch (error) {
      console.error('Error signing out:', error);
    }
  }

  return (
    <aside className="hidden md:flex md:w-64 bg-white shadow-md flex-col">
      <div className="p-4 border-b">
        <h2 className="text-xl font-semibold text-gray-800">Task Dashboard</h2>
      </div>
      <div className="p-4 flex-1">
        <div className="bg-gray-100 rounded-lg p-4 mb-4">
          <h3 className="font-medium text-gray-700">User Profile</h3>
          {isLoading ? (
            <p className="text-sm text-gray-500 mt-1">Loading...</p>
          ) : session ? (
            <>
              <p className="text-sm text-gray-700 mt-1">{session.user?.email || session.user?.name || 'Logged in user'}</p>
              <p className="text-xs text-gray-500 mt-1">ID: {session.user?.id}</p>
            </>
          ) : (
            <p className="text-sm text-gray-500 mt-1">Not logged in</p>
          )}
        </div>
      </div>
      <div className="p-4 border-t">
        <button
          onClick={handleSignOut}
          className="w-full bg-red-500 hover:bg-red-600 text-white py-2 px-4 rounded-md transition duration-200"
        >
          Sign Out
        </button>
      </div>
    </aside>
  )
}