'use client';

import React, { createContext, useContext, useState, ReactNode } from 'react';

interface ChatSession {
  id: string;
  title: string;
  last_updated: string;
}

interface ChatStoreContextType {
  currentSessionId: string | null;
  setCurrentSessionId: (id: string | null) => void;
  chatSessions: ChatSession[];
  setChatSessions: (sessions: ChatSession[]) => void;
  addChatSession: (session: ChatSession) => void;
}

const ChatStoreContext = createContext<ChatStoreContextType | undefined>(undefined);

export function ChatStoreProvider({ children }: { children: ReactNode }) {
  const [currentSessionId, setCurrentSessionId] = useState<string | null>(null);
  const [chatSessions, setChatSessions] = useState<ChatSession[]>([]);

  const addChatSession = (session: ChatSession) => {
    setChatSessions((prev) => {
      // Avoid duplicates based on session ID
      if (!prev.some(s => s.id === session.id)) {
        return [...prev, session];
      }
      return prev;
    });
  };

  const value = {
    currentSessionId,
    setCurrentSessionId,
    chatSessions,
    setChatSessions,
    addChatSession,
  };

  return (
    <ChatStoreContext.Provider value={value}>
      {children}
    </ChatStoreContext.Provider>
  );
}

export function useChatStore() {
  const context = useContext(ChatStoreContext);
  if (!context) {
    throw new Error('useChatStore must be used within a ChatStoreProvider');
  }
  return context;
}
