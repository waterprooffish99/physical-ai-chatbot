import React from 'react';

// Define what data the Sidebar expects (optional)
interface SidebarProps {
  chatSessions?: any[]; // "Optional" array to prevent crashes
  onSelectSession?: (id: string | number) => void;
}

export default function Sidebar({ chatSessions = [], onSelectSession }: SidebarProps) {
  return (
    <div className="flex flex-col h-full p-4 bg-gray-900 text-white">
      <h2 className="text-xl font-bold mb-4 text-physical-ai-cyan">Chat History</h2>
      
      {/* Safe check: Only map if we actually have sessions */}
      {chatSessions.length === 0 ? (
        <p className="text-gray-500 text-sm italic">No history yet.</p>
      ) : (
        <ul className="flex-grow overflow-y-auto space-y-2">
          {chatSessions.map((session) => (
            <li key={session.id}>
              <button
                onClick={() => onSelectSession && onSelectSession(session.id)}
                className="w-full text-left p-2 hover:bg-gray-800 rounded text-sm truncate transition-colors"
              >
                {session.title || `Session ${session.id}`}
              </button>
            </li>
          ))}
        </ul>
      )}
      
      <div className="mt-auto pt-4 border-t border-gray-700">
        <p className="text-xs text-gray-500">Physical AI Course</p>
      </div>
    </div>
  );
}
