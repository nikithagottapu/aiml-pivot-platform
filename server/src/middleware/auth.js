import jwt from 'jsonwebtoken';
import { findById } from '../data/users.js';

// Protects a route: requires "Authorization: Bearer <token>", attaches the
// logged-in user to req.user, or responds 401.
export async function requireAuth(req, res, next) {
  const header = req.headers.authorization ?? '';
  const [scheme, token] = header.split(' ');

  if (scheme !== 'Bearer' || !token) {
    return res.status(401).json({ error: 'Missing or malformed Authorization header.' });
  }

  let payload;
  try {
    payload = jwt.verify(token, process.env.JWT_SECRET);
  } catch {
    return res.status(401).json({ error: 'Invalid or expired session. Please log in again.' });
  }

  const user = await findById(payload.sub);
  if (!user) {
    return res.status(401).json({ error: 'Account no longer exists.' });
  }

  req.user = user;
  next();
}
