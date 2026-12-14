import mongoose from 'mongoose';

export const ROLES = ['student', 'working_professional', 'learning_enthusiast'];

const userSchema = new mongoose.Schema(
  {
    firstName: { type: String, required: true, trim: true, maxlength: 80 },
    lastName: { type: String, required: true, trim: true, maxlength: 80 },
    email: { type: String, required: true, unique: true, lowercase: true, trim: true, maxlength: 254 },
    role: { type: String, required: true, enum: ROLES },
    isVerified: { type: Boolean, default: false },
    otpHash: { type: String, default: null },
    otpExpiresAt: { type: Number, default: null },
    otpSentAt: { type: Number, default: null },
    otpAttempts: { type: Number, default: 0 },
  },
  { timestamps: true }
);

userSchema.methods.toPublic = function () {
  const { _id, firstName, lastName, email, role, isVerified } = this;
  return { id: String(_id), firstName, lastName, email, role, isVerified };
};

export const User = mongoose.model('User', userSchema);
