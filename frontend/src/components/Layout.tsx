import { MessageSquare } from "lucide-react";

interface LayoutProps {
  children: React.ReactNode;
}

export function Layout({ children }: LayoutProps) {
  return (
    <div className="flex h-screen flex-col bg-gray-50">
      <header className="flex items-center gap-2 border-b bg-white px-6 py-4">
        <MessageSquare className="h-6 w-6 text-blue-600" />
        <h1 className="text-xl font-semibold text-gray-900">
          GuruSup Challenge
        </h1>
      </header>
      <main className="flex flex-1 overflow-hidden">{children}</main>
    </div>
  );
}
