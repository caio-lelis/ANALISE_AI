// src/api/client.js
export const API_BASE_URL = import.meta.env.VITE_API_BASE_URL;

function getToken(role) {
  // role: 'user' | 'admin'
  return localStorage.getItem(role === "admin" ? "admin_token" : "user_token");
}

async function request(
  path,
  { method = "GET", body, role = "user", headers = {} } = {}
) {
  const token = getToken(role);
  const res = await fetch(`${API_BASE_URL}${path}`, {
    method,
    headers: {
      "Content-Type": body instanceof FormData ? undefined : "application/json",
      ...(body instanceof FormData
        ? {}
        : { "Content-Type": "application/json" }),
      ...(token ? { Authorization: `Bearer ${token}` } : {}),
      ...headers,
    },
    body: body
      ? body instanceof FormData
        ? body
        : JSON.stringify(body)
      : undefined,
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    throw { status: res.status, ...err };
  }
  // Algumas respostas retornam {} (sem schema). Protege contra 204/empty
  try {
    return await res.json();
  } catch {
    return null;
  }
}

export const api = {
  // Usuário geral
  usuarios: {
    create: (payload) =>
      request("/api/usuarios/create", {
        method: "POST",
        body: payload,
        role: "user",
      }),
    login: async ({ username, password }) => {
      const params = new URLSearchParams();
      params.append("username", username);
      params.append("password", password);
      const res = await fetch(`${API_BASE_URL}/api/usuarios/login`, {
        method: "POST",
        headers: { "Content-Type": "application/x-www-form-urlencoded" },
        body: params.toString(),
      });
      if (!res.ok) throw new Error("Login inválido");
      const data = await res.json().catch(() => ({}));
      // Espera receber token JWT no payload retornado
      localStorage.setItem(
        "user_token",
        data?.access_token || data?.token || ""
      );
      return data;
    },
    all: () => request("/api/usuarios/all", { method: "GET", role: "admin" }), // visível para admin via token admin
    byId: (user_id) =>
      request(`/api/usuarios/${user_id}`, { method: "GET", role: "admin" }),
    update: (user_id, payload) =>
      request(`/api/usuarios/${user_id}`, {
        method: "PUT",
        body: payload,
        role: "admin",
      }),
    delete: (user_id) =>
      request(`/api/usuarios/${user_id}`, { method: "DELETE", role: "admin" }),
    patchMencoes: (user_id, qntd_mencoes_disp) =>
      request(`/api/usuarios/${user_id}/mencoes`, {
        method: "PATCH",
        body: { qntd_mencoes_disp },
        role: "admin",
      }),
  },
  // Políticos (todos exigem auth do usuário)
  politicos: {
    create: (payload) =>
      request("/api/politicos/create", {
        method: "POST",
        body: payload,
        role: "user",
      }),
    all: () => request("/api/politicos/all", { method: "GET", role: "user" }),
    byId: (id) =>
      request(`/api/politicos/${id}`, { method: "GET", role: "user" }),
    update: (id, payload) =>
      request(`/api/politicos/${id}`, {
        method: "PUT",
        body: payload,
        role: "user",
      }),
    delete: (id) =>
      request(`/api/politicos/${id}`, { method: "DELETE", role: "user" }),
  },
  // Admin
  admin: {
    signup: (payload) =>
      request("/api/admin/signup", {
        method: "POST",
        body: payload,
        role: "admin",
      }),
    login: async ({ username, password }) => {
      const params = new URLSearchParams();
      params.append("username", username);
      params.append("password", password);
      const res = await fetch(`${API_BASE_URL}/api/admin/login`, {
        method: "POST",
        headers: { "Content-Type": "application/x-www-form-urlencoded" },
        body: params.toString(),
      });
      if (!res.ok) throw new Error("Login inválido");
      const data = await res.json().catch(() => ({}));
      localStorage.setItem(
        "admin_token",
        data?.access_token || data?.token || ""
      );
      return data;
    },
  },
};
