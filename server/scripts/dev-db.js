// Local MongoDB for development when none is installed. The first run downloads
// the mongod binary. Data is kept in server/.data between runs.
import 'dotenv/config';
import fs from 'node:fs';
import { fileURLToPath } from 'node:url';
import { MongoMemoryServer } from 'mongodb-memory-server';

if (process.env.MONGODB_URI) {
  console.log('MONGODB_URI is set, so no local database is needed.');
} else {
  // Without this the download location depends on the folder npm was started from.
  process.env.MONGOMS_DOWNLOAD_DIR ??= fileURLToPath(new URL('../node_modules/.cache/mongodb-memory-server', import.meta.url));
  const dbPath = fileURLToPath(new URL('../.data', import.meta.url));
  fs.mkdirSync(dbPath, { recursive: true });
  const mongo = await MongoMemoryServer.create({ instance: { port: 27017, dbPath, storageEngine: 'wiredTiger' } });
  console.log(`Local MongoDB ready on ${mongo.getUri()}`);
  setInterval(() => {}, 1 << 30);
  for (const signal of ['SIGINT', 'SIGTERM']) {
    process.on(signal, async () => {
      await mongo.stop({ doCleanup: false });
      process.exit(0);
    });
  }
}
