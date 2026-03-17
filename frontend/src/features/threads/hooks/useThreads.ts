import { useQuery } from "@tanstack/react-query";
import { threadService } from "../data/thread.service";
import { threadKeys } from "./threadKeys";

export function useThreadsQuery() {
  return useQuery({
    queryKey: threadKeys.lists(),
    queryFn: () => threadService.getThreads(),
    refetchInterval: 5000,
  });
}

export function useThreadDetailQuery(threadId: string | null) {
  return useQuery({
    queryKey: threadKeys.detail(threadId!),
    queryFn: () => threadService.getThread(threadId!),
    enabled: !!threadId,
    refetchInterval: 5000,
  });
}
