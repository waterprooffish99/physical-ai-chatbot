'use client';

import React, { useState } from 'react';

interface ChatInputProps {
  onSendMessage: (message: string) => void;
  loading: boolean;
}

export default function ChatInput({ onSendMessage, loading }: ChatInputProps) {
  const [input, setInput] = useState<string>('');

  const handleSend = () => {
    if (input.trim()) {
      onSendMessage(input);
      setInput('');
    }
  };

  return (
    <div className="p-4 border-t border-gray-700 flex items-center">
      <input
        type="text"
        value={input}
        onChange={(e) => setInput(e.target.value)}
        onKeyPress={(e) => {
          if (e.key === 'Enter' && !loading) {
            handleSend();
          }
        }}
        placeholder="Type your message..."
        className="flex-grow p-3 rounded-lg bg-gray-800 text-white border border-gray-600 focus:outline-none focus:ring-2 focus:ring-physical-ai-blue"
        disabled={loading}
      />
      <button
        onClick={handleSend}
        className="ml-4 p-3 bg-physical-ai-blue text-white rounded-lg hover:bg-physical-ai-cyan focus:outline-none focus:ring-2 focus:ring-physical-ai-blue"
        disabled={loading}
      >
        Send
      </button>
    </div>
  );
}
