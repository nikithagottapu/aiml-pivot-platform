import { test } from 'node:test';
import assert from 'node:assert/strict';
import { sendOtpEmail } from '../src/lib/email.js';

test('Brevo gets the code, and its errors are raised', async (t) => {
  process.env.BREVO_API_KEY = 'k';
  process.env.EMAIL_FROM = 'me@example.com';
  let sent;
  const fetchMock = t.mock.method(globalThis, 'fetch', async (url, options) => {
    sent = JSON.parse(options.body);
    return new Response('{}', { status: 201 });
  });
  await sendOtpEmail('friend@example.com', '123456');
  assert.equal(sent.to[0].email, 'friend@example.com');
  assert.match(sent.textContent, /123456/);

  fetchMock.mock.mockImplementation(async () => new Response('bad key', { status: 401 }));
  await assert.rejects(sendOtpEmail('friend@example.com', '123456'), /401/);
});
