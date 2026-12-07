import crypto from 'node:crypto';

const OTP_TTL_MINUTES = Number(process.env.OTP_TTL_MINUTES || 10);

// 6-digit numeric code, e.g. "042817". randomInt is cryptographically strong.
export function generateOtp() {
  return String(crypto.randomInt(0, 1_000_000)).padStart(6, '0');
}

export function hashOtp(otp) {
  return crypto.createHash('sha256').update(otp).digest('hex');
}

export function otpExpiryTimestamp() {
  return Date.now() + OTP_TTL_MINUTES * 60 * 1000;
}

export function isOtpValid({ otpHash, otpExpiresAt }, submittedOtp) {
  if (!otpHash || !otpExpiresAt) return false;
  if (Date.now() > otpExpiresAt) return false;
  return hashOtp(submittedOtp) === otpHash;
}

// Stand-in for actually sending an email. Logs the OTP to the server console
// so you can test the flow end to end right now. Swap this for a real email
// service (SMTP account, SendGrid, etc.) later — nothing else needs to change,
// every route calls this one function to "send" the code.
export function sendOtpEmail(email, otp) {
  console.log(`\n[stub email] To: ${email}`);
  console.log(`[stub email] Your UpshiftAI verification code is: ${otp}`);
  console.log(`[stub email] (expires in ${OTP_TTL_MINUTES} minutes)\n`);
}
