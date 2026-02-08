// Proxy auth requests to the backend API
// Since we're using custom JWT authentication instead of Better Auth,
// this proxy should return appropriate responses to prevent client errors
// For Better Auth internal endpoints that don't exist, return mock responses immediately
import { NextRequest } from 'next/server';

// Get API base URL from environment
const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000';

export async function GET(request: NextRequest) {
  // Extract the auth sub-path from the URL
  const { pathname, search } = new URL(request.url);
  const authPath = pathname.replace('/api/auth', '');

  // For Better Auth internal endpoints that don't exist in our custom JWT system,
  // return appropriate responses immediately to prevent any network calls and timeouts
  if (authPath.includes('-provider') || authPath.includes('/-provider') || authPath.includes('display-name')) {
    // Return a mock response for Better Auth internal provider endpoints
    return Response.json({}, { status: 200 });
  }

  try {
    // Forward request to backend for actual auth endpoints
    const backendUrl = `${API_BASE_URL}/auth${authPath}${search || ''}`;

    // Add timeout to prevent hanging requests
    const controller = new AbortController();
    const timeoutId = setTimeout(() => controller.abort(), 5000); // 5 second timeout

    const response = await fetch(backendUrl, {
      method: 'GET',
      headers: {
        ...Object.fromEntries(request.headers.entries()),
        'Content-Type': 'application/json',
      },
      signal: controller.signal
    });

    clearTimeout(timeoutId);

    // Try to parse JSON response, fallback to empty object if failed
    let data = {};
    try {
      data = await response.json();
    } catch (parseError) {
      console.warn('Failed to parse response JSON:', parseError);
    }

    return Response.json(data, {
      status: response.status,
      headers: response.headers
    });
  } catch (error) {
    console.error('Auth GET error:', error);
    // Return mock response to prevent client-side errors
    if (error instanceof Error && error.name === 'AbortError') {
      // Handle timeout
      return Response.json({ error: 'Request timeout' }, { status: 408 });
    }
    return Response.json({ error: 'Internal server error' }, { status: 500 });
  }
}

export async function POST(request: NextRequest) {
  // Extract the auth sub-path from the URL
  const { pathname, search } = new URL(request.url);
  const authPath = pathname.replace('/api/auth', '');

  // For Better Auth internal endpoints that don't exist in our custom JWT system,
  // return appropriate responses immediately to prevent any network calls and timeouts
  if (authPath.includes('-provider') || authPath.includes('/-provider') || authPath.includes('display-name')) {
    // Return a mock response for Better Auth internal provider endpoints
    return Response.json({}, { status: 200 });
  }

  try {
    // Get request body
    const body = await request.text();

    // Forward request to backend for actual auth endpoints
    const backendUrl = `${API_BASE_URL}/auth${authPath}${search || ''}`;

    // Add timeout to prevent hanging requests
    const controller = new AbortController();
    const timeoutId = setTimeout(() => controller.abort(), 5000); // 5 second timeout

    const response = await fetch(backendUrl, {
      method: 'POST',
      headers: {
        ...Object.fromEntries(request.headers.entries()),
        'Content-Type': 'application/json',
      },
      body: body,
      signal: controller.signal
    });

    clearTimeout(timeoutId);

    // Try to parse JSON response, fallback to empty object if failed
    let data = {};
    try {
      data = await response.json();
    } catch (parseError) {
      console.warn('Failed to parse response JSON:', parseError);
    }

    return Response.json(data, {
      status: response.status,
      headers: response.headers
    });
  } catch (error) {
    console.error('Auth POST error:', error);
    // Return mock response to prevent client-side errors
    if (error instanceof Error && error.name === 'AbortError') {
      // Handle timeout
      return Response.json({ error: 'Request timeout' }, { status: 408 });
    }
    return Response.json({ error: 'Internal server error' }, { status: 500 });
  }
}