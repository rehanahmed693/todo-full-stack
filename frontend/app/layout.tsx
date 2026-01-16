// frontend/app/layout.tsx
// Basic layout structure

import '../styles/globals.css';
import { AuthProvider } from './providers';
import ClientProviders from '../components/ui/ClientProviders';
import ClientNotificationWrapper from '../components/ui/ClientNotificationWrapper';

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body className="min-h-screen bg-gray-50">
        <AuthProvider>
          <ClientProviders>
            <div className="min-h-screen bg-gray-50">
              {children}
            </div>
            <ClientNotificationWrapper />
          </ClientProviders>
        </AuthProvider>
      </body>
    </html>
  );
}