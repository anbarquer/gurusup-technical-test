import { MessageSquare, Loader2 } from "lucide-react";
import { useThreadsQuery } from "../hooks/useThreads";

interface ThreadListProps {
  selectedId: string | null;
  onSelect: (id: string) => void;
}

export function ThreadList({ selectedId, onSelect }: ThreadListProps) {
  const { data: threads, isLoading, isError } = useThreadsQuery();

  if (isLoading) {
    return (
      <div className="flex items-center justify-center p-8">
        <Loader2 className="h-6 w-6 animate-spin text-gray-400" />
      </div>
    );
  }

  if (isError) {
    return (
      <div className="p-4 text-center text-sm text-red-500">
        Failed to load threads
      </div>
    );
  }

  if (!threads?.length) {
    return (
      <div className="flex flex-col items-center gap-2 p-8 text-gray-400">
        <MessageSquare className="h-8 w-8" />
        <p className="text-sm">No threads yet</p>
        <p className="text-xs">
          Send a message via the API to create a thread
        </p>
      </div>
    );
  }

  return (
    <div className="flex flex-col">
      {threads.map((thread) => (
        <button
          key={thread.id}
          onClick={() => onSelect(thread.id)}
          className={`border-b px-4 py-3 text-left transition-colors hover:bg-gray-50 ${
            selectedId === thread.id ? "bg-blue-50" : ""
          }`}
        >
          <div className="flex items-center justify-between">
            <span className="text-xs font-medium uppercase text-gray-500">
              {thread.channel_type}
            </span>
            <span className="text-xs text-gray-400">
              {thread.messages_count} msgs
            </span>
          </div>
          <p className="mt-1 truncate text-sm text-gray-700">
            {thread.last_message_body || "No messages"}
          </p>
        </button>
      ))}
    </div>
  );
}
