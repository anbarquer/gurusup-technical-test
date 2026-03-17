import { Loader2, MessageSquare } from "lucide-react";
import { useThreadDetailQuery } from "../hooks/useThreads";
import { useEffect, useRef, useState } from "react";

interface ThreadDetailProps {
  threadId: string | null;
}

export function ThreadDetail({ threadId }: ThreadDetailProps) {
  const { data: thread, isLoading, isError } = useThreadDetailQuery(threadId);

  const [messages, setMessages] = useState<any[]>([]);
  const [input, setInput] = useState("");
  const wsRef = useRef<WebSocket | null>(null);
  const bottomRef = useRef<HTMLDivElement>(null);

  // Sync initial messages from API
  useEffect(() => {
    if (thread?.messages) {
      setMessages(thread.messages);
    }
  }, [thread]);

  // WebSocket connection (reconnect when thread changes)
  useEffect(() => {
    if (!threadId) return;

    const ws = new WebSocket("ws://localhost:8000/ws/chat");

    ws.onopen = () => {
      console.log("WS connected");
    };

    ws.onmessage = (event) => {
      const data = JSON.parse(event.data);

      // Backend sends { message: {...} }
      if (data.message?.direction === "outbound") {
        setMessages((prev) => [...prev, data.message]);
      }
    };

    ws.onclose = (event) => {
      console.log("WS closed", event.reason);
    };

    ws.onerror = (err) => {
      console.error("WS error", err);
    };

    wsRef.current = ws;

    return () => {
      if (ws.readyState === WebSocket.OPEN) {
        ws.close();
      }
    };
  }, [threadId]);

  // Auto scroll
  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  const sendMessage = () => {
    if (
      !input.trim() ||
      !wsRef.current ||
      wsRef.current.readyState !== WebSocket.OPEN
    ) {
      console.warn("WebSocket not ready");
      return;
    }

    // Optimistic message
    const tempMessage = {
      id: Date.now().toString(),
      body: input,
      direction: "inbound",
      created_at: new Date().toISOString(),
    };

    setMessages((prev) => [...prev, tempMessage]);

    wsRef.current.send(
      JSON.stringify({
        content: input,
        thread_id: threadId,
      })
    );

    setInput("");
  };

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
      {/* Header */}
      <div className="border-b bg-white px-6 py-3">
        <h2 className="font-medium text-gray-900">
          Thread #{thread.id.slice(-6)}
        </h2>

        <span className="text-xs text-gray-500 flex items-center gap-2 mt-1">
          <span
            className={`rounded px-2 py-0.5 text-[10px] font-medium ${
              thread.channel_type === "websocket"
                ? "bg-green-100 text-green-700"
                : "bg-gray-100 text-gray-700"
            }`}
          >
            {thread.channel_type}
          </span>
          <span>{messages.length} messages</span>
        </span>
      </div>

      {/* Messages */}
      <div className="flex-1 overflow-y-auto p-6">
        <div className="mx-auto flex max-w-2xl flex-col gap-4">
          {messages.map((msg) => (
            <div
              key={msg.id}
              className={`flex ${
                msg.direction === "outbound"
                  ? "justify-start"
                  : "justify-end"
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
          <div ref={bottomRef} />
        </div>
      </div>

      {/* Chat input */}
      <div className="border-t bg-white px-6 py-4">
        <div className="flex gap-2">
          <input
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Type a message..."
            className="flex-1 rounded-lg border px-4 py-2 text-sm"
            onKeyDown={(e) => {
              if (e.key === "Enter") sendMessage();
            }}
          />
          <button
            onClick={sendMessage}
            className="rounded-lg bg-blue-600 px-4 py-2 text-sm text-white"
          >
            Send
          </button>
        </div>
      </div>
    </div>
  );
}