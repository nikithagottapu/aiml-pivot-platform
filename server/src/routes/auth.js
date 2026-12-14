import { Router } from 'express';
import jwt from 'jsonwebtoken';
import rateLimit from 'express-rate-limit';
import { User, ROLES } from '../models/User.js';
import { wrap, isString } from '../lib/http.js';
import { issueOtp, hashOtp, resendCooldownMs, MAX_ATTEMPTS } from '../lib/otp.js';

const normalize = (email) => email.trim().toLowerCase();
const coolingDown = (user) => user.otpSentAt && Date.now() - user.otpSentAt < resendCooldownMs();
const TOO_SOON = { error: 'A code was just sent. Wait a moment before asking for another.' };

export function authRoutes({ sendOtp }) {
  const router = Router();
  router.use(rateLimit({ windowMs: 15 * 60 * 1000, limit: 100, standardHeaders: true, legacyHeaders: false }));

  router.post('/signup', wrap(async (req, res) => {
    const { firstName, lastName, email, role } = req.body ?? {};
    if (!isString(firstName, 80) || !isString(lastName, 80) || !isString(email) || !isString(role)) {
      return res.status(400).json({ error: 'firstName, lastName, email, and role are all required.' });
    }
    if (!ROLES.includes(role)) {
      return res.status(400).json({ error: `role must be one of: ${ROLES.join(', ')}` });
    }
    if (!/^\S+@\S+\.\S+$/.test(email.trim())) {
      return res.status(400).json({ error: 'That email address does not look valid.' });
    }

    let user = await User.findOne({ email: normalize(email) });
    if (user?.isVerified) {
      return res.status(409).json({ error: 'An account with this email already exists. Try logging in instead.' });
    }
    if (user && coolingDown(user)) return res.status(429).json(TOO_SOON);

    user ??= new User({ email: normalize(email) });
    user.set({ firstName, lastName, role });
    await issueOtp(user, sendOtp);
    res.status(201).json({ message: 'Check your email for a verification code.', email: user.email });
  }));

  router.post('/request-otp', wrap(async (req, res) => {
    const { email } = req.body ?? {};
    if (!isString(email)) return res.status(400).json({ error: 'email is required.' });

    const user = await User.findOne({ email: normalize(email) });
    if (!user?.isVerified) {
      return res.status(404).json({ error: 'No verified account found for that email. Try signing up first.' });
    }
    if (coolingDown(user)) return res.status(429).json(TOO_SOON);

    await issueOtp(user, sendOtp);
    res.json({ message: 'A new code has been sent.' });
  }));

  // Finishes both signup and login.
  router.post('/verify-otp', wrap(async (req, res) => {
    const { email, otp } = req.body ?? {};
    if (!isString(email) || !isString(otp, 12)) {
      return res.status(400).json({ error: 'email and otp are required.' });
    }

    // Count the attempt atomically so parallel guesses cannot exceed the limit.
    const user = await User.findOneAndUpdate(
      {
        email: normalize(email),
        otpHash: { $ne: null },
        otpExpiresAt: { $gt: Date.now() },
        otpAttempts: { $lt: MAX_ATTEMPTS },
      },
      { $inc: { otpAttempts: 1 } },
      { new: true }
    );
    if (!user || user.otpHash !== hashOtp(otp)) {
      return res.status(401).json({ error: 'That code is incorrect or has expired. Request a new one if it keeps failing.' });
    }

    user.set({ otpHash: null, otpExpiresAt: null, isVerified: true });
    await user.save();
    const token = jwt.sign({ sub: user.id }, process.env.JWT_SECRET, { expiresIn: '7d' });
    res.json({ token, user: user.toPublic() });
  }));

  return router;
}
