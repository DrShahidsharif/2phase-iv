"use client";

import React, { useState, useRef, useEffect } from 'react';
import { useSession, getAccessToken } from '@/lib/auth-client';
import { motion, AnimatePresence } from 'framer-motion';
import { MessageCircle, X, Send, User, Loader } from 'lucide-react';

interface ChatWindowProps {
  onTaskAdded?: () => void;  // Callback to refresh task list when a task is added via chat
}

const ChatWindow: React.FC<ChatWindowProps> = ({ onTaskAdded }) => {
  const [isOpen, setIsOpen] = useState(false);
  const [messages, setMessages] = useState<any[]>([]);
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [conversationId, setConversationId] = useState<string | null>(null);
  const messagesEndRef = useRef<HTMLDivElement>(null);
  const sessionData = useSession();
  const session = sessionData?.data;

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!inputValue.trim() || isLoading) return;

    const userMessage = {
      id: Date.now(),
      content: inputValue,
      role: 'user' as const,
      timestamp: new Date().toISOString()
    };

    // Add user message to UI immediately
    setMessages(prev => [...prev, userMessage]);
    setInputValue('');
    setIsLoading(true);

    try {
      // Get the access token
      const accessToken = getAccessToken();
      console.log('Access token:', accessToken); // Verify token exists

      // Check if token is valid (not null/empty)
      if (!accessToken) {
        console.error('No access token available!');
        throw new Error('Authentication required - no access token found');
      }

      // Call the backend orchestrator endpoint using hardcoded URL for testing
      const token = getAccessToken();
      console.log('Token for orchestrator call:', token);

      let headers: Record<string, string> = {
        'Content-Type': 'application/json',
      };
      if (token) {
        headers['Authorization'] = `Bearer ${token}`;
      }
      console.log('Headers for orchestrator call:', headers);

      const requestBody = {
        conversation_id: conversationId,
        message: inputValue,
        user_id: session?.user?.id
      };
      console.log('Request body for orchestrator:', requestBody);

      const response = await fetch('http://localhost:8000/api/orchestrate', {
        method: 'POST',
        headers: headers,
        body: JSON.stringify(requestBody)
      });
      console.log('Response received from orchestrator:', response.status);

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const data = await response.json();

      // Update conversation ID if this is the first message
      if (!conversationId) {
        setConversationId(data.conversation_id);
      }

      const aiMessage = {
        id: Date.now() + 1,
        content: data.response,
        role: 'assistant' as const,
        timestamp: data.timestamp
      };

      setMessages(prev => [...prev, aiMessage]);

      // Check if the response indicates a task was added to trigger refresh
      if (data.response.toLowerCase().includes('task') &&
          (data.response.toLowerCase().includes('added') ||
           data.response.toLowerCase().includes('created'))) {
        // Call the callback to refresh the task list
        if (onTaskAdded) {
          onTaskAdded();
        }
      }
    } catch (error) {
      console.error('Error sending message:', error);
      const errorMessage = {
        id: Date.now() + 1,
        content: 'Sorry, I couldn\'t process your request. Could you try rephrasing?',
        role: 'assistant' as const,
        timestamp: new Date().toISOString()
      };
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <>
      {/* Floating Action Button */}
      <motion.button
        initial={{ scale: 0, y: 20 }}
        animate={{
          scale: isOpen ? 0 : 1,
          y: isOpen ? 20 : 0,
        }}
        whileHover={{ scale: 1.15 }}
        whileTap={{ scale: 0.95 }}
        whileFocus={{ scale: 1.05 }}
        transition={{
          scale: { type: "spring", stiffness: 500, damping: 25 },
          y: { type: "spring", stiffness: 500, damping: 25 }
        }}
        onClick={() => setIsOpen(true)}
        className={`fixed bottom-6 right-6 z-50 bg-gradient-to-r from-blue-500/90 to-indigo-600/90 text-white p-4 rounded-full shadow-xl backdrop-blur-md ${
          isOpen ? 'hidden' : 'flex'
        } items-center justify-center border border-white/30 ring-1 ring-white/20 hover:shadow-2xl transition-shadow duration-300`}
        aria-label="Open chat"
      >
        <MessageCircle size={24} />
      </motion.button>

      {/* Chat Window */}
      <AnimatePresence>
        {isOpen && (
          <motion.div
            initial={{ opacity: 0, scale: 0.7, y: 50, rotateX: 15 }}
            animate={{ opacity: 1, scale: 1, y: 0, rotateX: 0 }}
            exit={{ opacity: 0, scale: 0.7, y: 50, rotateX: 15 }}
            transition={{
              type: "spring",
              damping: 25,
              stiffness: 300,
              duration: 0.4,
              ease: [0.23, 1, 0.32, 1]
            }}
            className="fixed bottom-6 right-6 w-full max-w-[95vw] sm:max-w-md h-[60vh] md:h-[600px] max-h-[80vh] bg-white rounded-2xl shadow-2xl border border-gray-300 flex flex-col z-50 overflow-hidden"
          >
            {/* Header */}
            <div className="bg-gradient-to-r from-blue-600 to-indigo-600 p-4 text-white flex justify-between items-center">
              <h3 className="font-semibold">AI Task Assistant</h3>
              <button
                onClick={() => setIsOpen(false)}
                className="text-white hover:text-gray-200 transition-colors bg-white/20 rounded-full p-2 min-h-[32px] min-w-[32px] flex items-center justify-center"
                aria-label="Close chat"
              >
                <X size={20} />
              </button>
            </div>

            {/* Messages Container */}
            <div className="flex-1 overflow-y-auto p-4 space-y-4 bg-gray-100">
              {messages.length === 0 && !isLoading ? (
                <div className="flex flex-col items-center justify-center h-full text-center p-4 text-gray-600">
                  <MessageCircle size={48} className="mb-4 text-blue-500" />
                  <h3 className="text-lg font-medium mb-2 text-gray-800">AI Task Assistant</h3>
                  <p className="text-sm text-gray-600">How can I help you manage your tasks today?</p>
                  <p className="text-xs mt-2 text-gray-500">Try asking me to add, list, or complete tasks</p>
                </div>
              ) : (
                <AnimatePresence>
                  {messages.map((message) => (
                    <motion.div
                      key={message.id}
                      initial={{ opacity: 0, y: 20 }}
                      animate={{ opacity: 1, y: 0 }}
                      exit={{ opacity: 0, y: -20 }}
                      className={`flex ${
                        message.role === 'user' ? 'justify-end' : 'justify-start'
                      }`}
                    >
                      <div
                        className={`max-w-[80%] rounded-2xl px-4 py-3 ${
                          message.role === 'user'
                            ? 'bg-blue-500 text-white rounded-br-none border border-blue-600 shadow-sm'
                            : 'bg-white text-gray-800 border border-gray-300 rounded-bl-none shadow-sm'
                        }`}
                      >
                        <div className="flex items-start gap-2">
                          {message.role === 'assistant' && (
                            <div className="mt-0.5 text-blue-600">
                              <User size={16} />
                            </div>
                          )}
                          <p className="whitespace-pre-wrap">{message.content}</p>
                          {message.role === 'user' && (
                            <div className="mt-0.5 text-blue-100">
                              <User size={16} />
                            </div>
                          )}
                        </div>
                      </div>
                    </motion.div>
                  ))}

                  {isLoading && (
                    <motion.div
                      initial={{ opacity: 0, y: 20 }}
                      animate={{ opacity: 1, y: 0 }}
                      className="flex justify-start"
                    >
                      <div className="bg-white text-gray-800 border border-gray-300 rounded-2xl rounded-bl-none px-4 py-3 max-w-[80%] shadow-sm">
                        <div className="flex items-center gap-2">
                          <Loader className="animate-spin text-blue-500" size={16} />
                          <span>Thinking...</span>
                        </div>
                      </div>
                    </motion.div>
                  )}
                </AnimatePresence>
              )}
              <div ref={messagesEndRef} />
            </div>

            {/* Input Area */}
            <form onSubmit={handleSubmit} className="border-t border-gray-300 p-4 bg-gray-50">
              <div className="flex gap-2">
                <input
                  type="text"
                  value={inputValue}
                  onChange={(e) => setInputValue(e.target.value)}
                  placeholder="Ask me to add, list, update, or complete tasks..."
                  className="flex-1 border border-gray-300 rounded-full px-4 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500 bg-white text-gray-900 placeholder-gray-500"
                  disabled={isLoading}
                />
                <motion.button
                  type="submit"
                  disabled={!inputValue.trim() || isLoading}
                  whileHover={{ scale: inputValue.trim() && !isLoading ? 1.05 : 1 }}
                  whileTap={{ scale: 0.95 }}
                  className={`bg-blue-600 text-white p-2 rounded-full ${
                    !inputValue.trim() || isLoading
                      ? 'opacity-50 cursor-not-allowed'
                      : 'hover:bg-blue-700'
                  }`}
                  aria-label="Send message"
                >
                  <Send size={20} />
                </motion.button>
              </div>
            </form>
          </motion.div>
        )}
      </AnimatePresence>
    </>
  );
};

export default ChatWindow;