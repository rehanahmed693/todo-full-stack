'use client';

import { ReactNode } from 'react';
import { NotificationProvider } from '../../contexts/NotificationContext';

// Client wrapper for providers that need client-side functionality
export default function ClientProviders({ children }: { children: ReactNode }) {
  return (
    <NotificationProvider>
      {children}
      {/* ClientNotificationWrapper will be rendered inside the layout */}
    </NotificationProvider>
  );
}