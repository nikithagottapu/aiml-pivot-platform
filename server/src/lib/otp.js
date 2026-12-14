import crypto from 'node:crypto';
import { sendOtpEmail } from './email.js';

export const MAX_ATTEMPTS = 5;
const ttlMinutes = () => Number(process.env.OTP_TTL_MINUTES || 10);
export const resendCooldownMs = () => Number(process.env.OTP_RESEND_SECONDS ?? 30) * 1000;

export const generateOtp = () => String(crypto.randomInt(0, 1_000_000)).padStart(6, '0');
export const hashOtp = (otp) => crypto.createHash('sha256').update(otp).digest('hex');

export async function issueOtp(user, send = sendOtpEmail) {
  const otp = generateOtp();
  user.otpHash = hashOtp(otp);
  user.otpSentAt = Date.now();
  user.otpExpiresAt = Date.now() + ttlMinutes() * 60 * 1000;
  user.otpAttempts = 0;
  await user.save();
  try {
    await send(user.email, otp);
  } catch (err) {
    console.error('Could not send the code:', err.message);
    user.otpSentAt = null; // let them retry straight away
    await user.save();
    throw Object.assign(new Error('We could not send the email. Try again shortly.'), { status: 503, expose: true });
  }
}
