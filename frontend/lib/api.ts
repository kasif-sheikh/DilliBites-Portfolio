const BASE = "http://" + "localhost:4000" + "/api/v1";
const AI_BASE = BASE;

function getToken() {
  if (typeof window === "undefined") return null;
  return localStorage.getItem("token");
}

function clearSession() {
  if (typeof window === "undefined") return;

  localStorage.removeItem("token");
  localStorage.removeItem("user");
}

async function requestWithBase<T>(
  base: string,
  path: string,
  init: RequestInit = {}
): Promise<T> {
  const token = getToken();

  const headers: Record<string, string> = {
    "Content-Type": "application/json",
    ...(init.headers as Record<string, string>),
  };

  if (token) {
    headers["Authorization"] = "Bearer " + token;
  }

  const res = await fetch(base + path, {
    ...init,
    headers,
  });

  let json: any;

  try {
    json = await res.json();
  } catch {
    json = {};
  }

  if (res.status === 401) {
    clearSession();

    if (typeof window !== "undefined") {
      window.location.href = "/login";
    }

    throw new Error("Session expired. Please sign in again.");
  }

  if (!res.ok) {
    throw new Error(
      json?.message ||
        json?.error?.message ||
        json?.error ||
        "Request failed"
    );
  }

  return json as T;
}

async function request<T>(
  path: string,
  init: RequestInit = {}
): Promise<T> {
  return requestWithBase<T>(BASE, path, init);
}

export const api = {
  get: <T>(path: string) => {
    return request<T>(path);
  },

  post: <T>(path: string, body: unknown) => {
    return request<T>(path, {
      method: "POST",
      body: JSON.stringify(body),
    });
  },

  put: <T>(path: string, body: unknown) => {
    return request<T>(path, {
      method: "PUT",
      body: JSON.stringify(body),
    });
  },

  patch: <T>(path: string, body: unknown) => {
    return request<T>(path, {
      method: "PATCH",
      body: JSON.stringify(body),
    });
  },

  delete: <T>(path: string) => {
    return request<T>(path, {
      method: "DELETE",
    });
  },
};

export const aiApi = {
  post: <T>(path: string, body: unknown) => {
    return requestWithBase<T>(AI_BASE, path, {
      method: "POST",
      body: JSON.stringify(body),
    });
  },
};