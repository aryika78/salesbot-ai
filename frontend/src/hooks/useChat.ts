import { useState, useRef, useCallback } from 'react';
import { sendMessage, LeadInfo } from '../services/api';

export interface Message {
  id: string;
  role: 'user' | 'assistant';
  content: string;
}

export function useChat() {
  const [messages, setMessages] = useState<Message[]>([
    {
      id: '0',
      role: 'assistant',
      content: "Hi there! 👋 I'm the FlowSync assistant. I can help you learn about our AI-powered project management platform. What would you like to know?",
    },
  ]);
  const [isLoading, setIsLoading] = useState(false);
  const [capturedLead, setCapturedLead] = useState<LeadInfo | null>(null);
  const sessionId = useRef(crypto.randomUUID());

  const send = useCallback(async (text: string) => {
    const userMsg: Message = { id: Date.now().toString(), role: 'user', content: text };
    setMessages(prev => [...prev, userMsg]);
    setIsLoading(true);

    try {
      const response = await sendMessage(text, sessionId.current);
      const botMsg: Message = {
        id: (Date.now() + 1).toString(),
        role: 'assistant',
        content: response.reply,
      };
      setMessages(prev => [...prev, botMsg]);
      if (response.lead) setCapturedLead(response.lead);
    } catch {
      setMessages(prev => [
        ...prev,
        { id: (Date.now() + 1).toString(), role: 'assistant', content: "Sorry, I'm having trouble connecting. Please try again!" },
      ]);
    } finally {
      setIsLoading(false);
    }
  }, []);

  return { messages, isLoading, capturedLead, send };
}
