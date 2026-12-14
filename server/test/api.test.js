import { describe, test, before, after } from 'node:test';
import assert from 'node:assert/strict';
import { MongoMemoryServer } from 'mongodb-memory-server';
import mongoose from 'mongoose';
import { connectDb } from '../src/db.js';
import { createApp } from '../src/app.js';
import { Track, Topic } from '../src/models/content.js';
import { User } from '../src/models/User.js';

let mongo, server, base;
const codes = new Map();

// Node 18 only waits for hooks that sit inside a suite.
describe('API', () => {
before(async () => {
  process.env.JWT_SECRET = 'test-secret';
  process.env.OTP_RESEND_SECONDS = '0';
  mongo = await MongoMemoryServer.create();
  await connectDb(mongo.getUri());
  await User.init();
  await Track.create({ slug: 'python', name: 'Python', order: 0 });
  await Topic.create({
    key: 'python--x', trackSlug: 'python', order: 1, title: 'X', practiceInstructions: 'Do X',
    quiz: [{ q: 'Q?', options: ['a', 'b'], correct: 1, explanation: 'because' }],
  });
  server = createApp({ sendOtp: (email, otp) => codes.set(email, otp), aiUrl: 'http://127.0.0.1:1' }).listen(0);
  base = `http://127.0.0.1:${server.address().port}/api`;
});

after(async () => {
  server.close();
  await mongoose.disconnect();
  await mongo.stop();
});

async function call(method, path, body, token) {
  const res = await fetch(base + path, {
    method,
    headers: { 'content-type': 'application/json', ...(token && { authorization: `Bearer ${token}` }) },
    body: body && JSON.stringify(body),
  });
  return { status: res.status, body: await res.json() };
}

const person = (email) => ({ firstName: 'Ada', lastName: 'L', email, role: 'student' });

async function login(email) {
  await call('POST', '/auth/signup', person(email));
  return (await call('POST', '/auth/verify-otp', { email, otp: codes.get(email) })).body.token;
}

test('signup, verify, then login with a fresh code', async () => {
  assert.ok(await login('a@example.com'));
  assert.equal((await call('POST', '/auth/signup', person('A@example.com'))).status, 409);
  await call('POST', '/auth/request-otp', { email: 'a@example.com' });
  const res = await call('POST', '/auth/verify-otp', { email: 'a@example.com', otp: codes.get('a@example.com') });
  assert.equal(res.status, 200);
  assert.equal(res.body.user.otpHash, undefined);
});

test('a code stops working after five wrong guesses', async () => {
  const email = 'b@example.com';
  await call('POST', '/auth/signup', person(email));
  const wrong = codes.get(email) === '000000' ? '111111' : '000000';
  for (let i = 0; i < 5; i++) await call('POST', '/auth/verify-otp', { email, otp: wrong });
  assert.equal((await call('POST', '/auth/verify-otp', { email, otp: codes.get(email) })).status, 401);
});

test('a failed email is reported and can be retried at once', async () => {
  process.env.OTP_RESEND_SECONDS = '30';
  const failing = createApp({ sendOtp: async () => { throw new Error('smtp down'); } }).listen(0);
  const good = base;
  base = `http://127.0.0.1:${failing.address().port}/api`;
  const first = await call('POST', '/auth/signup', person('e@example.com'));
  const second = await call('POST', '/auth/signup', person('e@example.com'));
  base = good;
  failing.close();
  process.env.OTP_RESEND_SECONDS = '0';
  assert.equal(first.status, 503);
  assert.equal(second.status, 503);
});

test('non-string input is rejected', async () => {
  assert.equal((await call('POST', '/auth/request-otp', { email: { $ne: null } })).status, 400);
});

test('learning routes need a token', async () => {
  assert.equal((await call('GET', '/tracks')).status, 401);
});

test('content, quiz scoring, progress per account', async () => {
  const token = await login('c@example.com');
  const tracks = await call('GET', '/tracks', null, token);
  assert.equal(tracks.body.tracks[0].topics[0].key, 'python--x');

  const topic = await call('GET', '/topics/python--x', null, token);
  assert.deepEqual(topic.body.topic.quiz, [{ q: 'Q?', options: ['a', 'b'] }]);

  const quiz = await call('POST', '/topics/python--x/quiz', { question: 0, choice: 1, date: '2026-12-13' }, token);
  assert.equal(quiz.body.correct, true);

  await call('PUT', '/progress/python--x', { completed: true, date: '2026-12-13' }, token);
  const mine = await call('GET', '/progress', null, token);
  assert.deepEqual(mine.body, { completed: ['python--x'], activityDates: ['2026-12-13'] });

  const other = await call('GET', '/progress', null, await login('d@example.com'));
  assert.deepEqual(other.body.completed, []);

  const hint = await call('POST', '/topics/python--x/hint', { code: 'print(1)' }, token);
  assert.equal(hint.status, 503);
});
});
