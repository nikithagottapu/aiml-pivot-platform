import mongoose from 'mongoose';

const progressSchema = new mongoose.Schema({
  userId: { type: mongoose.Schema.Types.ObjectId, ref: 'User', required: true, unique: true },
  completed: { type: [String], default: [] }, // topic keys
  activityDates: { type: [String], default: [] }, // YYYY-MM-DD in the learner's timezone
});

export const Progress = mongoose.model('Progress', progressSchema);
