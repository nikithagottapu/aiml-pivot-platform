// Dev-only storage: a JSON file on disk, read/written through lowdb.
//
// This stands in for a real database so the signup -> OTP -> login flow can be
// built and tested right now. It is NOT MongoDB. When you're ready to deploy
// for real, this is the ONE file that needs to change: swap `readDb`/`writeDb`
// below for Mongoose model calls, and nothing in routes/ or middleware/ has to
// change, since they only ever go through src/data/users.js.
import { JSONFilePreset } from 'lowdb/node';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const dbFile = path.join(__dirname, '..', '..', 'dev.db.json');

const defaultData = { users: [] };

let dbPromise;

export function getDb() {
  if (!dbPromise) {
    dbPromise = JSONFilePreset(dbFile, defaultData);
  }
  return dbPromise;
}
