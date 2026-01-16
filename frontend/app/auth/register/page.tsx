// frontend/app/auth/register/page.tsx
// Register page

'use client';

import { useRouter } from 'next/navigation';
import { useState } from 'react';
import RegisterForm from '../../../components/auth/RegisterForm';
import { useAuth } from '../../../hooks/useAuth';
import Link from 'next/link';

export default function RegisterPage() {
  const { register, isLoading, error } = useAuth();
  const router = useRouter();

  const handleRegister = async (credentials) => {
    try {
      await register(credentials);
      // Redirect to dashboard after successful registration
      router.push('/dashboard/tasks');
    } catch (err) {
      // Error is handled by the useAuth hook
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-blue-50 to-indigo-100 py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-md w-full space-y-8">
        <div className="text-center">
          <div className="mx-auto h-12 w-12 flex items-center justify-center rounded-full bg-green-100">
            <svg className="h-6 w-6 text-green-600" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M18 9v3m0 0v3m0-3h3m-3 0h-3m-2-5a4 4 0 11-8 0 4 4 0 018 0zM3 20a6 6 0 0112 0v1H3v-1z" />
            </svg>
          </div>
          <h2 className="mt-6 text-3xl font-extrabold text-gray-900">
            Create a new account
          </h2>
          <p className="mt-2 text-sm text-gray-600">
            Get started with our task management platform
          </p>
        </div>

        <div className="mt-8 bg-white py-8 px-6 shadow rounded-xl">
          <RegisterForm
            onRegister={handleRegister}
            loading={isLoading}
            error={error}
          />

          <div className="mt-6 text-center text-sm text-gray-600">
            Already have an account?{' '}
            <Link href="/auth/login" className="font-medium text-blue-600 hover:text-blue-500">
              Sign in
            </Link>
          </div>
        </div>
      </div>
    </div>
  );
}