import React from 'react';
import { ChatStoreProvider } from '@/lib/chatStore';

export default function ChatLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <ChatStoreProvider>
      <section className="flex flex-col h-screen">
        {/* Could add a header here */}
        <main className="flex-grow flex flex-col">
          {children}
        </main>
        {/* Could add a footer here */}
      </section>
    </ChatStoreProvider>
  );
}
