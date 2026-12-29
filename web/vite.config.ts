import { defineConfig } from "vite"
import react from "@vitejs/plugin-react"
export default defineConfig({
  plugins: [react()],
  cacheDir: "../.local/vite",
  build: { outDir: "../.local/web-dist", emptyOutDir: true },
  server: { port: 5173, strictPort: true },
})
