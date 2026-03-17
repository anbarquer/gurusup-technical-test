import { useState } from "react";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { Layout } from "@/components/Layout";
import { ThreadList } from "@/features/threads/components/ThreadList";
import { ThreadDetail } from "@/features/threads/components/ThreadDetail";

const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      retry: 1,
      staleTime: 2000,
    },
  },
});

export default function App() {
  const [selectedThreadId, setSelectedThreadId] = useState<string | null>(null);

  return (
    <QueryClientProvider client={queryClient}>
      <Layout>
        {/* Thread list sidebar */}
        <aside className="w-80 overflow-y-auto border-r bg-white">
          <ThreadList
            selectedId={selectedThreadId}
            onSelect={setSelectedThreadId}
          />
        </aside>

        {/* Thread detail */}
        <ThreadDetail threadId={selectedThreadId} />
      </Layout>
    </QueryClientProvider>
  );
}
