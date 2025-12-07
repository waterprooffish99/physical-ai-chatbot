// frontend/lib/userSettings.ts

const USER_ID_STORAGE_KEY = 'rag_chatbot_user_id';

export const userSettings = {
  getUserId(): string | null {
    if (typeof window !== 'undefined') {
      return localStorage.getItem(USER_ID_STORAGE_KEY);
    }
    return null;
  },

  setUserId(userId: string): void {
    if (typeof window !== 'undefined') {
      localStorage.setItem(USER_ID_STORAGE_KEY, userId);
    }
  },

  clearUserId(): void {
    if (typeof window !== 'undefined') {
      localStorage.removeItem(USER_ID_STORAGE_KEY);
    }
  },
};
