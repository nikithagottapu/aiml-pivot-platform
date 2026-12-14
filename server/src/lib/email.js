import nodemailer from 'nodemailer';

let transport;

// Brevo sends over HTTPS, for hosts that block email ports (BREVO_API_KEY and EMAIL_FROM).
async function sendWithBrevo(email, subject, text) {
  const res = await fetch('https://api.brevo.com/v3/smtp/email', {
    method: 'POST',
    headers: { 'api-key': process.env.BREVO_API_KEY, 'content-type': 'application/json' },
    body: JSON.stringify({
      sender: { name: 'UpshiftAI', email: process.env.EMAIL_FROM },
      to: [{ email }],
      subject,
      textContent: text,
    }),
    signal: AbortSignal.timeout(15000),
  });
  if (!res.ok) throw new Error(`Brevo answered ${res.status}: ${(await res.text()).slice(0, 200)}`);
}

// Uses Brevo if configured, else Gmail if configured. With neither, the code is
// printed to the terminal for local development, and never in production.
export async function sendOtpEmail(email, otp) {
  const user = process.env.GMAIL_USER;
  // Google shows app passwords in groups of four; the spaces are not part of it.
  const pass = process.env.GMAIL_APP_PASSWORD?.replace(/\s/g, '');
  const minutes = Number(process.env.OTP_TTL_MINUTES || 10);

  const subject = 'Your UpshiftAI verification code';
  const text = `Your UpshiftAI verification code is ${otp}. It expires in ${minutes} minutes.\n\nIf you did not ask for it, ignore this email.`;

  if (process.env.BREVO_API_KEY && process.env.EMAIL_FROM) return sendWithBrevo(email, subject, text);

  if (!user || !pass) {
    if (process.env.NODE_ENV === 'production') throw new Error('No email service is configured.');
    console.log(`\n[stub email] To: ${email}`);
    console.log(`[stub email] Your UpshiftAI verification code is: ${otp}`);
    console.log(`[stub email] (expires in ${minutes} minutes)\n`);
    return;
  }

  transport ??= nodemailer.createTransport({
    service: 'gmail',
    auth: { user, pass },
    connectionTimeout: 10000,
    socketTimeout: 20000,
  });
  await transport.sendMail({
    from: { name: 'UpshiftAI', address: user },
    to: { name: '', address: email },
    subject,
    text,
  });
}
