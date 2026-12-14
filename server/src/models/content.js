// Written by python/load_content.py; the API only reads these.
import mongoose from 'mongoose';

const trackSchema = new mongoose.Schema(
  { slug: String, name: String, description: String, order: Number },
  { versionKey: false }
);

const topicSchema = new mongoose.Schema(
  {
    key: String,
    trackSlug: String,
    order: Number,
    title: String,
    theory: String,
    explanation: String,
    exampleCode: String,
    diagramSvg: String,
    practiceInstructions: String,
    hint: String,
    starterCode: String,
    solutionCode: String,
    quiz: [{ _id: false, q: String, options: [String], correct: Number, explanation: String }],
  },
  { versionKey: false }
);

export const Track = mongoose.model('Track', trackSchema, 'tracks');
export const Topic = mongoose.model('Topic', topicSchema, 'topics');
