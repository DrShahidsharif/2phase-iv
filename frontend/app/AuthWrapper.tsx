'use client';

import { ReactNode } from 'react';
// Using a simple wrapper since we're using custom JWT authentication
// Completely avoid any Better Auth dependencies to prevent network requests

export default function AuthWrapper({ children }: { children: ReactNode }) {
  // Simple passthrough wrapper - no auth provider needed with custom JWT system
  return <>{children}</>;
}