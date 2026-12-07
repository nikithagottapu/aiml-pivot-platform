// User data access. Every route and middleware talks to users ONLY through
// this file — never to db.js directly. That keeps the swap to a real
// database (see db.js) contained to these two files.
import { getDb } from './db.js';

export const ROLES = ['student', 'working_professional', 'learning_enthusiast'];

function normalizeEmail(email) {
  return String(email).trim().toLowerCase();
}

export async function findByEmail(email) {
  const db = await getDb();
  const target = normalizeEmail(email);
  return db.data.users.find((u) => u.email === target) ?? null;
}

export async function findById(id) {
  const db = await getDb();
  return db.data.users.find((u) => u.id === id) ?? null;
}

// Creates the user record if the email is new. If the email already exists,
// returns the existing record untouched (signup is safe to retry, e.g. if
// someone didn't finish verifying the first time).
export async function findOrCreateUser({ firstName, lastName, email, role }) {
  const db = await getDb();
  const normalized = normalizeEmail(email);
  const existing = db.data.users.find((u) => u.email === normalized);
  if (existing) return existing;

  const user = {
    id: crypto.randomUUID(),
    firstName: String(firstName).trim(),
    lastName: String(lastName).trim(),
    email: normalized,
    role,
    isVerified: false,
    otpHash: null,
    otpExpiresAt: null,
    createdAt: new Date().toISOString(),
    updatedAt: new Date().toISOString(),
  };
  db.data.users.push(user);
  await db.write();
  return user;
}

export async function setOtp(email, otpHash, expiresAt) {
  const db = await getDb();
  const user = db.data.users.find((u) => u.email === normalizeEmail(email));
  if (!user) return null;
  user.otpHash = otpHash;
  user.otpExpiresAt = expiresAt;
  user.updatedAt = new Date().toISOString();
  await db.write();
  return user;
}

export async function clearOtp(email) {
  const db = await getDb();
  const user = db.data.users.find((u) => u.email === normalizeEmail(email));
  if (!user) return null;
  user.otpHash = null;
  user.otpExpiresAt = null;
  await db.write();
  return user;
}

export async function markVerified(email) {
  const db = await getDb();
  const user = db.data.users.find((u) => u.email === normalizeEmail(email));
  if (!user) return null;
  user.isVerified = true;
  user.updatedAt = new Date().toISOString();
  await db.write();
  return user;
}

export function toPublic(user) {
  if (!user) return null;
  const { otpHash, otpExpiresAt, ...publicFields } = user;
  return publicFields;
}
