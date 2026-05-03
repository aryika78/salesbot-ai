import ChatWidget from './components/ChatWidget';

export default function App() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 to-indigo-50 flex flex-col items-center justify-center p-8">
      <div className="text-center max-w-2xl">
        <h1 className="text-5xl font-bold text-gray-900 mb-4">
          Flow<span className="text-indigo-600">Sync</span>
        </h1>
        <p className="text-xl text-gray-600 mb-6">
          AI-powered project management that helps teams deliver 3x faster.
        </p>
        <p className="text-gray-400 text-sm">
          Click the chat icon in the bottom-right to talk to our AI assistant.
        </p>
      </div>
      <ChatWidget />
    </div>
  );
}
