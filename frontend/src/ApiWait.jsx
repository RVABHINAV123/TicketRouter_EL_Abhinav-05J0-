import { useEffect, useState } from "react";
import { RefreshCw } from "lucide-react";

export default function ApiWait({ children }) {
  const [slow, setSlow] = useState(false);
  useEffect(() => {
    const timer = setTimeout(() => setSlow(true), 3500);
    return () => clearTimeout(timer);
  }, []);

  return (
    <div className="dashboard-loading" role="status">
      <RefreshCw size={20} className="spin" />
      {slow && import.meta.env.VITE_PUBLIC_DEMO === "1"
        ? "Connecting to TicketRouter. The free server can take a minute to start. This page will update automatically."
        : children}
    </div>
  );
}
