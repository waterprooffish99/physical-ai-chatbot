'use client';

import React, { useState, useEffect } from 'react';
import ChatInput from '@/components/chat/ChatInput';
import ChatMessages from '@/components/chat/ChatMessages';
import Sidebar from '@/components/chat/Sidebar'; // Import Sidebar
import { chatService } from '@/services/chatService';
import { useChatStore } from '@/lib/chatStore'; // Import useChatStore
import { userSettings } from '@/lib/userSettings'; // Import userSettings

interface Message {
  id: number | string;
  text: string;
  sender: 'user' | 'ai';
  timestamp?: string;
}

export default function ChatPage() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [loading, setLoading] = useState<boolean>(false);
  const [currentAiMessageId, setCurrentAiMessageId] = useState<number | string | null>(null);

  const { currentSessionId, setCurrentSessionId, chatSessions, setChatSessions } = useChatStore();

  const [activeUserId, setActiveUserId] = useState<string>('default-user'); // Initialize with a default or empty string

  // Load user ID from settings on component mount and when settings change
  useEffect(() => {
    const storedUserId = userSettings.getUserId();
    if (storedUserId) {
      setActiveUserId(storedUserId);
    }
  }, []); // Empty dependency array means this runs once on mount

  // Fetch initial chat sessions and set a default if none selected, depends on activeUserId
  useEffect(() => {
    const fetchSessions = async () => {
      if (activeUserId) { // Only fetch if activeUserId is available
        const sessions = await chatService.fetchChatSessions(activeUserId);
        setChatSessions(sessions);
        if (sessions.length > 0 && !currentSessionId) {
          setCurrentSessionId(sessions[0].id);
        }
      }
    };
    fetchSessions();
  }, [activeUserId, currentSessionId, setChatSessions, setCurrentSessionId]);

  // Fetch messages for the current session
  useEffect(() => {
    if (currentSessionId && activeUserId) { // Only fetch if both activeUserId and currentSessionId are available
      const fetchMessages = async () => {
        setLoading(true);
        const fetchedMessages = await chatService.fetchChatMessages(currentSessionId);
        setMessages(fetchedMessages);
        setLoading(false);
      };
      fetchMessages();
    } else {
      setMessages([]); // Clear messages if no session is selected
    }
  }, [currentSessionId, activeUserId]); // Add activeUserId to dependencies

  const handleSendMessage = async (message: string) => {
    if (!activeUserId) {
      console.warn("No user ID set. Please set your user ID in settings.");
      setMessages((prevMessages) => [
        ...prevMessages,
        { id: Date.now(), text: "Please set your User ID in settings before sending messages.", sender: 'ai' },
      ]);
      return;
    }

    if (!currentSessionId) {
      // Handle case where no session is selected, e.g., create a new session
      console.warn("No session selected, creating a new one (placeholder)");
      const newSessionId = `session-${Date.now()}`;
      setCurrentSessionId(newSessionId);
      // Logic to actually create a new session on backend/store
      // For now, assume it's created and proceed
      const userMessage: Message = { id: Date.now(), text: message, sender: 'user' };
      setMessages((prevMessages) => [...prevMessages, userMessage]);
      setLoading(true);
      // Proceed with sending message to the newly created session
    } else {
      const userMessage: Message = { id: Date.now(), text: message, sender: 'user' };
      setMessages((prevMessages) => [...prevMessages, userMessage]);
      setLoading(true);
    }

    const aiMessageId = Date.now() + 1;
    setCurrentAiMessageId(aiMessageId);
    setMessages((prevMessages) => [...prevMessages, { id: aiMessageId, text: '', sender: 'ai' }]);

    try {
      await chatService.sendChatMessageStream(
        { user_id: activeUserId, session_id: currentSessionId || '', query_text: message },
        (chunk) => {
          setMessages((prevMessages) => {
            const lastMessage = prevMessages[prevMessages.length - 1];
            if (lastMessage && lastMessage.id === aiMessageId && lastMessage.sender === 'ai') {
              return [
                ...prevMessages.slice(0, -1),
                { ...lastMessage, text: lastMessage.text + chunk },
              ];
            }
            return [...prevMessages, { id: Date.now(), text: chunk, sender: 'ai' }];
          });
        },
        () => {
          setLoading(false);
          setCurrentAiMessageId(null);
          // After a message is sent, you might want to refresh sessions
          // For now, let's just log
          console.log('Stream completed.');
        },
        (error) => {
          console.error('Streaming error:', error);
          setMessages((prevMessages) => {
            const lastMessage = prevMessages[prevMessages.length - 1];
            if (lastMessage && lastMessage.id === aiMessageId && lastMessage.sender === 'ai') {
              return [
                ...prevMessages.slice(0, -1),
                { ...lastMessage, text: lastMessage.text + `\nError: ${error.message}` },
              ];
            }
            return [...prevMessages, { id: Date.now(), text: `Error: ${error.message}`, sender: 'ai' }];
          });
          setLoading(false);
          setCurrentAiMessageId(null);
        }
      );
    } catch (error) {
      console.error('Send message error:', error);
      setMessages((prevMessages) => [
        ...prevMessages,
        { id: Date.now(), text: `Error: ${error instanceof Error ? error.message : String(error)}`, sender: 'ai' },
      ]);
      setLoading(false);
      setCurrentAiMessageId(null);
    }
  };

  const handleSelectSession = (sessionId: string) => {
    setCurrentSessionId(sessionId);
  };

  return (
    <div className="flex h-screen bg-physical-ai-slate text-physical-ai-cyan">
      <Sidebar
        chatSessions={chatSessions}
        onSelectSession={handleSelectSession}
        currentSessionId={currentSessionId}
      />
      <div className="flex flex-col flex-grow">
        <ChatMessages messages={messages} />
        <ChatInput onSendMessage={handleSendMessage} loading={loading} />
      </div>
    </div>
  );
}