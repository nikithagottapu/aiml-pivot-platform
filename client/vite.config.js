import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
  plugins: [react()],
  // `vite preview` also uses the proxy above; this lets a temporary Cloudflare link reach it.
  preview: { port: 4173, strictPort: true, allowedHosts: ['.trycloudflare.com'] },
  server: { port: 5173, strictPort: true, proxy: { '/api': process.env.API_URL || 'http://127.0.0.1:4000' } },
});
