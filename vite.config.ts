import { defineConfig } from "vite";
export default defineConfig(({ mode }) => ({
  base: "./",
  build: {
    outDir: mode === "yandex" ? "dist-yandex" : "dist",
    target: ["es2022", "chrome74"],
  },
}));
