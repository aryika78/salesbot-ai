export interface LeadInfo {
  name: string;
  email: string;
  requirement: string;
}

export interface ChatResponse {
  reply: string;
  lead: LeadInfo | null;
}

export async function sendMessage(message: string, sessionId: string): Promise<ChatResponse> {
  const res = await fetch('/chat', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ message, session_id: sessionId }),
  });
  if (!res.ok) throw new Error('Failed to send message');
  return res.json();
}
