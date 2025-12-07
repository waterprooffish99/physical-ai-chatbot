import { processStreamingResponse } from '@/lib/streaming';

const BACKEND_API_URL = process.env.NEXT_PUBLIC_BACKEND_API_URL || 'http://localhost:8001';

interface ChatMessageRequest {
  user_id: string;
  session_id?: string;
  query_text: string;
}

interface Message {
  id: number | string;
  text: string;
  sender: 'user' | 'ai';
  timestamp?: string;
}

interface ChatSession {
  id: string;
  title: string;
  last_updated: string;
}

export const chatService = {
  async sendChatMessageStream(
    request: ChatMessageRequest,
    onChunk: (chunk: string) => void,
    onComplete: () => void,
    onError: (error: Error) => void
  ): Promise<void> {
    try {
      const response = await fetch(`${BACKEND_API_URL}/chat`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(request),
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || `HTTP error! status: ${response.status}`);
      }

      await processStreamingResponse(response, onChunk, onComplete, onError);
    } catch (error) {
      onError(error instanceof Error ? error : new Error(String(error)));
    }
  },

  async fetchChatSessions(userId: string): Promise<ChatSession[]> {
    // This is a placeholder. In a real app, this would fetch from a backend endpoint.
    // For now, return mock data.
    console.log('Mock: Fetching chat sessions for user:', userId);
    return [
      { id: 'session-1', title: 'About Next.js', last_updated: new Date().toISOString() },
      { id: 'session-2', title: 'React Hooks Deep Dive', last_updated: new Date().toISOString() },
    ];
  },

  async fetchChatMessages(sessionId: string): Promise<Message[]> {
    // This is a placeholder. In a real app, this would fetch from a backend endpoint.
    // For now, return mock data.
    console.log('Mock: Fetching messages for session:', sessionId);
    if (sessionId === 'session-1') {
      return [
        { id: 1, text: 'Hi, what is Next.js?', sender: 'user', timestamp: new Date().toISOString() },
        { id: 2, text: 'Next.js is a React framework...', sender: 'ai', timestamp: new Date().toISOString() },
      ];
    } else if (sessionId === 'session-2') {
      return [
        { id: 3, text: 'Tell me about useEffect.', sender: 'user', timestamp: new Date().toISOString() },
        { id: 4, text: 'The useEffect hook allows you to perform side effects...', sender: 'ai', timestamp: new Date().toISOString() },
      ];
    }
    return [];
  }
};
