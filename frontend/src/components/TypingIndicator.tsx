export default function TypingIndicator() {
  return (
    <div className="flex items-center gap-1 px-4 py-3 max-w-[80px] bg-gray-100 rounded-2xl rounded-bl-sm">
      <span className="w-2 h-2 bg-gray-400 rounded-full animate-bounce [animation-delay:0ms]"></span>
      <span className="w-2 h-2 bg-gray-400 rounded-full animate-bounce [animation-delay:150ms]"></span>
      <span className="w-2 h-2 bg-gray-400 rounded-full animate-bounce [animation-delay:300ms]"></span>
    </div>
  );
}
