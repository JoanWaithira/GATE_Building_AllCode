import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import cesium from 'vite-plugin-cesium'

// https://vite.dev/config/
export default defineConfig({
  plugins: [react(), cesium()],
  server: {
    proxy: {
      // ── Forecast API (backend) ────────────────────────────────────────────
      "/forecasts": { target: "http://127.0.0.1:8010", changeOrigin: true },
      "/forecasts-csv": { target: "http://127.0.0.1:8010", changeOrigin: true },
      "/meters":    { target: "http://127.0.0.1:8010", changeOrigin: true },
      // ── MCP Chat server (chatbot only) ────────────────────────────────────
      "/chat":      { target: "http://127.0.0.1:8010", changeOrigin: true },
      "/health":    { target: "http://127.0.0.1:8010", changeOrigin: true },
    },
  },
});
