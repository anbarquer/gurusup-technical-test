import { render, screen } from "@testing-library/react";
import { ThreadDetail } from "./ThreadDetail";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";

describe("ThreadDetail", () => {
  it("shows placeholder when no thread selected", () => {
    const queryClient = new QueryClient();

    render(
      <QueryClientProvider client={queryClient}>
        <ThreadDetail threadId={null} />
      </QueryClientProvider>
    );

    expect(
      screen.getByText(/select a thread/i)
    ).toBeInTheDocument();
  });
});