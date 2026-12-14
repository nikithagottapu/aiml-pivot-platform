import 'dotenv/config';
import { createApp } from './app.js';
import { connectDb } from './db.js';

if (!process.env.JWT_SECRET) {
  console.error('JWT_SECRET is not set. Copy .env.example to .env first.');
  process.exit(1);
}

// The database may still be starting (the first local run downloads it).
for (;;) {
  try {
    await connectDb();
    break;
  } catch (err) {
    console.log(`Waiting for MongoDB: ${err.message}`);
    await new Promise((resolve) => setTimeout(resolve, 3000));
  }
}
const port = process.env.PORT || 4000;
createApp().listen(port, () => console.log(`UpshiftAI backend listening on http://localhost:${port}`));
