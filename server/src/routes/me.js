import { Router } from 'express';
import { requireAuth } from '../middleware/auth.js';
import { toPublic } from '../data/users.js';

const router = Router();

// This is the gate: only a valid token (from verify-otp or login) gets past
// requireAuth. Reaching this route is "the user is now using the platform."
router.get('/me', requireAuth, (req, res) => {
  res.json({ user: toPublic(req.user) });
});

export default router;
