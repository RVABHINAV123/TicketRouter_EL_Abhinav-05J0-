import axios from "axios";

const api = axios.create({
  baseURL: import.meta.env?.VITE_API_BASE_URL,
  timeout: 120000,
});

const isTransient = (err) =>
  ["ERR_NETWORK", "ECONNABORTED", "ETIMEDOUT"].includes(err.code) ||
  [408, 502, 503, 504].includes(err.response?.status);

// Render can return a startup page instead of JSON while the free server wakes.
// Only retry reads, with one time budget for the entire operation.
async function read(url, params) {
  const deadline = Date.now() + api.defaults.timeout;
  let delay = 2000;
  while (Date.now() < deadline) {
    try {
      const response = await api.get(url, {
        params,
        timeout: Math.max(1, Math.min(45000, deadline - Date.now())),
      });
      if (response.data && typeof response.data === "object") return response.data;
    } catch (err) {
      if (!isTransient(err)) throw err;
    }

    if (Date.now() + delay >= deadline) break;
    await new Promise((resolve) => setTimeout(resolve, delay));
    delay = Math.min(delay * 2, 15000);
  }
  throw new Error("TicketRouter is still unreachable. Check your connection and try again.");
}

export const getHealth = () => read("/health");
export const getDashboardSummary = () => read("/api/reports/summary");
export const getQueueReport = () => read("/api/reports/queues");
export const getTickets = (params = {}) => read("/api/tickets", params);

export default api;

export const createTicket = async (ticket) => {
  // An idle tab may outlive the server. Wake it with a safe GET before writing.
  const health = await getHealth();
  if (!health.model_loaded) {
    throw new Error("The model is still starting. Your ticket was not sent. Try again shortly.");
  }
  try {
    const response = await api.post("/api/tickets", ticket);
    if (response.data?.ticket_number) return response.data;
  } catch (err) {
    if (!isTransient(err)) throw err;
  }
  throw new Error("We couldn't confirm submission. Check All Tickets before submitting again.");
};
