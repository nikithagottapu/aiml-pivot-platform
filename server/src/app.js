import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import express from 'express';
import cors from 'cors';
import { authRoutes } from './routes/auth.js';
import { learningRoutes } from './routes/learning.js';
import { requireAuth } from './middleware/auth.js';

export function createApp({
  sendOtp,
  aiUrl = process.env.AI_SERVICE_URL || 'http://127.0.0.1:8001',
  aiSecret = process.env.AI_SERVICE_SECRET || '',
} = {}) {
  const app = express();
  if (process.env.TRUST_PROXY) app.set('trust proxy', Number(process.env.TRUST_PROXY));
  app.use(cors({ origin: process.env.CLIENT_ORIGIN || 'http://localhost:5173' }));
  app.use(express.json({ limit: '50kb' }));

  app.get('/api/health', (req, res) => res.json({ ok: true }));
  app.use('/api/auth', authRoutes({ sendOtp }));
  app.use('/api', requireAuth, learningRoutes({ aiUrl, aiSecret }));

  // When hosted, this one service also serves the built React app.
  const dist = fileURLToPath(new URL('../../client/dist', import.meta.url));
  if (process.env.NODE_ENV === 'production' && fs.existsSync(dist)) {
    app.use(express.static(dist));
    app.get('*', (req, res) => res.sendFile(path.join(dist, 'index.html')));
  }

  app.use((err, req, res, next) => {
    if (err.expose && err.status >= 500) return res.status(err.status).json({ error: err.message });
    if (err.status && err.status < 500) return res.status(err.status).json({ error: 'Bad request.' });
    console.error(err);
    res.status(500).json({ error: 'Something went wrong on the server.' });
  });
  return app;
}
