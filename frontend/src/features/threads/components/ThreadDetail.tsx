import { Loader2, MessageSquare } from "lucide-react";
import { useThreadDetailQuery } from "../hooks/useThreads";

interface ThreadDetailProps {
  threadId: string | null;
}

export function ThreadDetail({ threadId }: ThreadDetailProps) {
  const { data: thread, isLoading, isError } = useThreadDetailQuery(threadId);

  if (!threadId) {
    return (
      <div className="flex flex-1 flex-col items-center justify-center gap-2 text-gray-400">
        <MessageSquare className="h-12 w-12" />
        <p>Select a thread to view messages</p>
      </div>
    );
  }

  if (isLoading) {
    return (
      <div className="flex flex-1 items-center justify-center">
        <Loader2 className="h-6 w-6 animate-spin text-gray-400" />
      </div>
    );
  }

  if (isError || !thread) {
    return (
      <div className="flex flex-1 items-center justify-center text-red-500">
        Failed to load thread
      </div>
    );
  }

  return (
    <div className="flex flex-1 flex-col">
      {/* Thread header */}
      <div className="border-b bg-white px-6 py-3">
        <h2 className="font-medium text-gray-900">
          Thread #{thread.id.slice(-6)}
        </h2>
        <span className="text-xs text-gray-500">
          {thread.channel_type} &middot; {thread.messages_count} messages
        </span>
      </div>

      {/* Messages */}
      <div className="flex-1 overflow-y-auto p-6">
        <div className="mx-auto flex max-w-2xl flex-col gap-4">
          {thread.messages.map((msg) => (
            <div
              key={msg.id}
              className={`flex ${
                msg.direction === "outbound" ? "justify-start" : "justify-end"
              }`}
            >
              <div
                className={`max-w-[75%] rounded-lg px-4 py-2 ${
                  msg.direction === "outbound"
                    ? "bg-gray-100 text-gray-800"
                    : "bg-blue-600 text-white"
                }`}
              >
                <p className="text-sm">{msg.body}</p>
                <p
                  className={`mt-1 text-xs ${
                    msg.direction === "outbound"
                      ? "text-gray-400"
                      : "text-blue-200"
                  }`}
                >
                  {new Date(msg.created_at).toLocaleTimeString()}
                </p>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Placeholder for chat input — candidate will implement this */}
      <div className="border-t bg-white px-6 py-4">
        <div className="flex items-center gap-2 rounded-lg border border-dashed border-gray-300 px-4 py-3 text-sm text-gray-400">
          Chat input will go here (Task 1: WebSocket channel)
        </div>
      </div>
    </div>
  );
}
