// API Client — Frontend service layer with backend interface ready
// Switch API_BASE_URL to connect backend when ready

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || "/api";

interface RequestOptions {
  method?: "GET" | "POST" | "PUT" | "DELETE";
  body?: unknown;
  headers?: Record<string, string>;
  token?: string;
}

async function request<T>(endpoint: string, options: RequestOptions = {}): Promise<T> {
  const { method = "GET", body, headers = {}, token } = options;

  const config: RequestInit = {
    method,
    headers: {
      "Content-Type": "application/json",
      ...headers,
    },
  };

  if (token) {
    config.headers["Authorization"] = `Bearer ${token}`;
  }

  if (body) {
    config.body = JSON.stringify(body);
  }

  try {
    const response = await fetch(`${API_BASE_URL}${endpoint}`, config);
    if (!response.ok) {
      throw new Error(`API Error: ${response.status} ${response.statusText}`);
    }
    return response.json();
  } catch (error) {
    // Fallback to local mock — allows frontend to run without backend
    console.warn(`API fallback for ${endpoint}:`, error);
    throw error;
  }
}

// Auth API
export const authApi = {
  login: (email: string, password: string) =>
    request<{ user: import("../types").User; token: string }>("/auth/login", {
      method: "POST",
      body: { email, password },
    }),

  register: (data: { email: string; password: string; firstName: string; lastName: string }) =>
    request<{ user: import("../types").User; token: string }>("/auth/register", {
      method: "POST",
      body: data,
    }),

  getProfile: (token: string) =>
    request<{ user: import("../types").User }>("/user/profile", { token }),

  updateProfile: (token: string, data: Partial<import("../types").User>) =>
    request<{ user: import("../types").User }>("/user/profile", {
      method: "PUT",
      body: data,
      token,
    }),
};

// Products API
export const productsApi = {
  list: (params?: { category?: string; page?: number; limit?: number; sort?: string; minPrice?: number; maxPrice?: number }) => {
    const query = new URLSearchParams();
    if (params) {
      Object.entries(params).forEach(([k, v]) => {
        if (v !== undefined && v !== null) query.set(k, String(v));
      });
    }
    return request<{ products: import("../types").Product[]; total: number; page: number; totalPages: number }>(
      `/products${query.toString() ? `?${query}` : ""}`
    );
  },

  getById: (id: string) =>
    request<{ product: import("../types").Product }>(`/products/${id}`),

  getBySlug: (slug: string) =>
    request<{ product: import("../types").Product }>(`/products/slug/${slug}`),

  getCategories: () =>
    request<{ categories: import("../types").Category[] }>("/categories"),
};

// Cart API
export const cartApi = {
  get: (token: string) =>
    request<{ items: import("../types").CartItem[] }>("/cart", { token }),

  add: (token: string, item: { productId: string; quantity: number; variantSelections?: { name: string; option: string }[] }) =>
    request<{ items: import("../types").CartItem[] }>("/cart", {
      method: "POST",
      body: item,
      token,
    }),

  update: (token: string, productId: string, quantity: number) =>
    request<{ items: import("../types").CartItem[] }>("/cart", {
      method: "PUT",
      body: { productId, quantity },
      token,
    }),

  remove: (token: string, productId: string) =>
    request<{ items: import("../types").CartItem[] }>(`/cart/${productId}`, {
      method: "DELETE",
      token,
    }),
};

// Checkout API
export const checkoutApi = {
  createOrder: (token: string, data: {
    items: import("../types").CartItem[];
    shippingAddress: import("../types").ShippingAddress;
    paymentMethodId: string;
  }) =>
    request<{ order: import("../types").Order }>("/checkout", {
      method: "POST",
      body: data,
      token,
    }),

  getOrders: (token: string) =>
    request<{ orders: import("../types").Order[] }>("/orders", { token }),
};

export default { authApi, productsApi, cartApi, checkoutApi };
