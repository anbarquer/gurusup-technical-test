export const threadKeys = {
  all: ["threads"] as const,
  lists: () => [...threadKeys.all, "list"] as const,
  detail: (id: string) => [...threadKeys.all, "detail", id] as const,
};
