'use client';

import React, { useState } from 'react';

interface SettingsModalProps {
  isOpen: boolean;
  onClose: () => void;
  initialUserId: string;
  onSave: (userId: string) => void;
}

export default function SettingsModal({ isOpen, onClose, initialUserId, onSave }: SettingsModalProps) {
  const [userId, setUserId] = useState(initialUserId);

  if (!isOpen) return null;

  const handleSave = () => {
    onSave(userId);
    onClose();
  };

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
      <div className="bg-gray-800 p-6 rounded-lg shadow-lg max-w-sm w-full border border-gray-700">
        <h2 className="text-xl font-bold text-white mb-4">Settings</h2>
        <div className="mb-4">
          <label htmlFor="userId" className="block text-gray-300 text-sm font-bold mb-2">
            User ID:
          </label>
          <input
            type="text"
            id="userId"
            className="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:shadow-outline bg-gray-700 border-gray-600"
            value={userId}
            onChange={(e) => setUserId(e.target.value)}
            placeholder="Enter User ID"
          />
        </div>
        <div className="flex justify-end gap-2">
          <button
            onClick={onClose}
            className="bg-gray-600 hover:bg-gray-500 text-white font-bold py-2 px-4 rounded focus:outline-none focus:shadow-outline"
          >
            Cancel
          </button>
          <button
            onClick={handleSave}
            className="bg-physical-ai-blue hover:bg-physical-ai-cyan text-white font-bold py-2 px-4 rounded focus:outline-none focus:shadow-outline"
          >
            Save
          </button>
        </div>
      </div>
    </div>
  );
}
