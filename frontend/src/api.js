
const API_BASE = import.meta.env.VITE_API_URL || "";

export async function api(path, { method = "GET", body, token } = {}) {
  let r;

  try {
    r = await fetch(`${API_BASE}/api${path}`, {
      method,
      headers: {
        "Content-Type": "application/json",
        ...(token ? { Authorization: "Bearer " + token } : {})
      },
      body: body ? JSON.stringify(body) : undefined
    });
  } catch {
    throw new Error("Cannot reach the Way-Finder server. Please try again later.");
  }

  const j = await r.json().catch(() => ({}));

  if (!r.ok) {
    throw new Error(j.error || "Request failed (" + r.status + ")");
  }

  return j;
}
