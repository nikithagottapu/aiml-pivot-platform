import mongoose from 'mongoose';

export const DEFAULT_URI = 'mongodb://127.0.0.1:27017/upshift';

export function connectDb(uri = process.env.MONGODB_URI || DEFAULT_URI) {
  return mongoose.connect(uri, { serverSelectionTimeoutMS: 10000 });
}
