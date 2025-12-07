'use client';

import React, { useState } from 'react';
import ChatInput from '../components/chat/ChatInput';
import ChatMessages from '../components/chat/ChatMessages';
import Sidebar from '../components/chat/Sidebar';

interface Message {
  id: number | string;
  text: string;
  sender: 'user' | 'ai';
}

export default function Home() {
  const [messages, setMessages] = useState<Message[]>([
    { id: 'welcome', text: 'Hello! I am your Physical AI Assistant. How can I help you today?', sender: 'ai' }
  ]);
  const [loading, setLoading] = useState(false);
  
  // YOUR NEW ID
  const userId = "784f9634-194a-4a93-81cb-9d5c345b2bbd"; 

  const handleSendMessage = async (text: string) => {
    const userMsg: Message = { id: Date.now(), text, sender: 'user' };
    setMessages((prev) => [...prev, userMsg]);
    setLoading(true);

    try {
      const response = await fetch('http://127.0.0.1:8001/api/chat/', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          user_id: userId,
          query_text: text,
          source_text: "user_chat", 
          use_skills: false
        }),
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || `Server error: ${response.statusText}`);
      }

      const data = await response.json();
      
      const aiMsg: Message = { 
        id: Date.now() + 1, 
        text: data.answer_text || "Empty response from AI", 
        sender: 'ai' 
      };
      setMessages((prev) => [...prev, aiMsg]);

    } catch (error: any) {
      console.error('Error sending message:', error);
      const errorMsg: Message = { 
        id: Date.now() + 1, 
        text: `Error: ${error.message}`, 
        sender: 'ai' 
      };
      setMessages((prev) => [...prev, errorMsg]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex h-screen bg-gray-900 text-white overflow-hidden">
      <div className="hidden md:block w-64 border-r border-gray-700">
        <Sidebar />
      </div>

      <div className="flex flex-col flex-grow">
        <header className="p-4 border-b border-gray-700 bg-gray-800 flex justify-between items-center">
          <h1 className="text-xl font-bold text-physical-ai-cyan">RAG Chatbot</h1>
          <span className="text-xs text-green-400">Connected to Brain: 🟢</span>
        </header>

        <ChatMessages messages={messages} />
        <ChatInput onSendMessage={handleSendMessage} loading={loading} />
      </div>
    </div>
  );
}
