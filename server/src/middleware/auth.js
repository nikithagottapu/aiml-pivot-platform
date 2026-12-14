import jwt from 'jsonwebtoken';
import { User } from '../models/User.js';
import { wrap } from '../lib/http.js';

export const requireAuth = wrap(async (req, res, next) => {
  const [scheme, token] = (req.headers.authorization ?? '').split(' ');
  if (scheme !== 'Bearer' || !token) {
    return res.status(401).json({ error: 'Missing or malformed Authorization header.' });
  }

  let payload;
  try {
    payload = jwt.verify(token, process.env.JWT_SECRET);
  } catch {
    return res.status(401).json({ error: 'Invalid or expired session. Please log in again.' });
  }

  const user = await User.findById(payload.sub).catch(() => null);
  if (!user) return res.status(401).json({ error: 'Account no longer exists.' });

  req.user = user;
  next();
});
