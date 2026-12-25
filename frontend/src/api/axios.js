
import axios from "axios";

const axiosInstance = axios.create({
  baseURL:
    import.meta.env.VITE_API_BASE_URL ||
    "http://localhost:8000",
  withCredentials: true,
});

let csrfToken = null;

axiosInstance.interceptors.request.use(async (config) => {
  const method = config.method?.toLowerCase();

  const unsafeMethods = ["post", "put", "patch", "delete"];

  if (unsafeMethods.includes(method)) {
    if (!csrfToken && !config.url?.includes("/accounts/csrf/")) {
      const response = await axios.get(
      `${axiosInstance.defaults.baseURL}/accounts/csrf/`,
      { withCredentials: true }
    );
    csrfToken = response.data.csrfToken;
}

    config.headers["X-CSRFToken"] = csrfToken;
  }

  return config;
});

export default axiosInstance;
