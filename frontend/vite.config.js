import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// The product JSON files (../products) and offer config (../config) live
// OUTSIDE the frontend folder, so the dev server must be allowed to read the parent folder.
export default defineConfig({
  plugins: [react()],
  server: { fs: { allow: [".."] } },
});
