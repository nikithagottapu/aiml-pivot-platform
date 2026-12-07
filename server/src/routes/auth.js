import { Router } from 'express';
import jwt from 'jsonwebtoken';
import {
  ROLES,
  findByEmail,
  findOrCreateUser,
  setOtp,
  clearOtp,
  markVerified,
  toPublic,
} from '../data/users.js';
import { generateOtp, hashOtp, otpExpiryTimestamp, isOtpValid, sendOtpEmail } from '../utils/otp.js';

const router = Router();

function issueToken(user) {
  return jwt.sign({ sub: user.id }, process.env.JWT_SECRET, { expiresIn: '7d' });
}

function sendNewOtp(user) {
  const otp = generateOtp();
  const expiresAt = otpExpiryTimestamp();
  return setOtp(user.email, hashOtp(otp), expiresAt).then(() => sendOtpEmail(user.email, otp));
}

// Step 1: collect profile details, create the (unverified) account, send an OTP.
router.post('/signup', async (req, res) => {
  const { firstName, lastName, email, role } = req.body ?? {};

  if (!firstName || !lastName || !email || !role) {
    return res.status(400).json({ error: 'firstName, lastName, email, and role are all required.' });
  }
  if (!ROLES.includes(role)) {
    return res.status(400).json({ error: `role must be one of: ${ROLES.join(', ')}` });
  }
  if (!/^\S+@\S+\.\S+$/.test(email)) {
    return res.status(400).json({ error: 'That email address does not look valid.' });
  }

  const user = await findOrCreateUser({ firstName, lastName, email, role });

  if (user.isVerified) {
    // Already a real account — don't re-signup, point them at login instead.
    return res.status(409).json({ error: 'An account with this email already exists. Try logging in instead.' });
  }

  await sendNewOtp(user);
  res.status(201).json({ message: 'Account created. Check your email for a verification code.', email: user.email });
});

// Step 2: verify the OTP from signup, mark the account verified, log them in.
router.post('/verify-otp', async (req, res) => {
  const { email, otp } = req.body ?? {};
  if (!email || !otp) {
    return res.status(400).json({ error: 'email and otp are required.' });
  }

  const user = await findByEmail(email);
  if (!user) {
    return res.status(404).json({ error: 'No account found for that email.' });
  }

  if (!isOtpValid(user, otp)) {
    return res.status(401).json({ error: 'That code is incorrect or has expired.' });
  }

  await clearOtp(user.email);
  if (!user.isVerified) await markVerified(user.email);

  const token = issueToken(user);
  res.json({ token, user: toPublic({ ...user, isVerified: true }) });
});

// Returning-user login, step 1: ask for a fresh OTP by email (no password).
router.post('/request-otp', async (req, res) => {
  const { email } = req.body ?? {};
  if (!email) return res.status(400).json({ error: 'email is required.' });

  const user = await findByEmail(email);
  if (!user || !user.isVerified) {
    // Don't reveal whether the email exists — generic message either way.
    return res.status(404).json({ error: 'No verified account found for that email. Try signing up first.' });
  }

  await sendNewOtp(user);
  res.json({ message: 'A new code has been sent.' });
});

// Returning-user login, step 2: submit the OTP, get a session token back.
router.post('/login', async (req, res) => {
  const { email, otp } = req.body ?? {};
  if (!email || !otp) {
    return res.status(400).json({ error: 'email and otp are required.' });
  }

  const user = await findByEmail(email);
  if (!user || !user.isVerified) {
    return res.status(404).json({ error: 'No verified account found for that email.' });
  }

  if (!isOtpValid(user, otp)) {
    return res.status(401).json({ error: 'That code is incorrect or has expired.' });
  }

  await clearOtp(user.email);
  const token = issueToken(user);
  res.json({ token, user: toPublic(user) });
});

export default router;
