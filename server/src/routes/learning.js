import { Router } from 'express';
import rateLimit from 'express-rate-limit';
import { Track, Topic } from '../models/content.js';
import { Progress } from '../models/Progress.js';
import { wrap, isString } from '../lib/http.js';

const validDate = (d) => typeof d === 'string' && /^\d{4}-\d{2}-\d{2}$/.test(d);
const publicProgress = (p) => ({ completed: p?.completed ?? [], activityDates: p?.activityDates ?? [] });

function updateProgress(userId, update) {
  return Progress.findOneAndUpdate({ userId }, update, { new: true, upsert: true });
}

export function learningRoutes({ aiUrl, aiSecret }) {
  const router = Router();

  router.get('/me', (req, res) => res.json({ user: req.user.toPublic() }));

  router.get('/tracks', wrap(async (req, res) => {
    const [tracks, topics] = await Promise.all([
      Track.find().sort({ order: 1 }).lean(),
      Topic.find({}, 'key trackSlug order title').sort({ order: 1 }).lean(),
    ]);
    res.json({
      tracks: tracks.map(({ slug, name, description }) => ({
        slug,
        name,
        description,
        topics: topics.filter((t) => t.trackSlug === slug).map(({ key, order, title }) => ({ key, order, title })),
      })),
    });
  }));

  router.get('/topics/:key', wrap(async (req, res) => {
    const topic = await Topic.findOne({ key: req.params.key }, '-_id').lean();
    if (!topic) return res.status(404).json({ error: 'Topic not found.' });
    // Answers stay on the server until the learner picks one.
    res.json({ topic: { ...topic, quiz: topic.quiz.map(({ q, options }) => ({ q, options })) } });
  }));

  router.post('/topics/:key/quiz', wrap(async (req, res) => {
    const { question, choice, date } = req.body ?? {};
    const topic = await Topic.findOne({ key: req.params.key }, 'quiz').lean();
    const item = Number.isInteger(question) ? topic?.quiz[question] : undefined;
    if (!item || !Number.isInteger(choice)) return res.status(400).json({ error: 'Unknown question or choice.' });

    const progress = validDate(date)
      ? await updateProgress(req.user._id, { $addToSet: { activityDates: date } })
      : await Progress.findOne({ userId: req.user._id });
    res.json({ correct: choice === item.correct, explanation: item.explanation, progress: publicProgress(progress) });
  }));

  router.get('/progress', wrap(async (req, res) => {
    res.json(publicProgress(await Progress.findOne({ userId: req.user._id })));
  }));

  router.put('/progress/:key', wrap(async (req, res) => {
    const { completed, date } = req.body ?? {};
    if (typeof completed !== 'boolean') return res.status(400).json({ error: 'completed must be true or false.' });
    if (!(await Topic.exists({ key: req.params.key }))) return res.status(404).json({ error: 'Topic not found.' });

    const update = completed
      ? { $addToSet: { completed: req.params.key, ...(validDate(date) && { activityDates: date }) } }
      : { $pull: { completed: req.params.key } };
    res.json(publicProgress(await updateProgress(req.user._id, update)));
  }));

  const hintLimit = rateLimit({
    windowMs: 60 * 60 * 1000,
    limit: 30,
    keyGenerator: (req) => req.user.id,
    standardHeaders: true,
    legacyHeaders: false,
    message: { error: 'Hint limit reached. Try again later.' },
  });

  router.post('/topics/:key/hint', hintLimit, wrap(async (req, res) => {
    const { code, output = '' } = req.body ?? {};
    if (!isString(code, 8000) || typeof output !== 'string') {
      return res.status(400).json({ error: 'code is required (up to 8000 characters).' });
    }
    const topic = await Topic.findOne({ key: req.params.key }, 'title practiceInstructions').lean();
    if (!topic?.practiceInstructions) return res.status(404).json({ error: 'This topic has no practice task.' });

    let reply;
    try {
      reply = await fetch(`${aiUrl}/hint`, {
        method: 'POST',
        headers: { 'content-type': 'application/json', 'x-internal-secret': aiSecret },
        body: JSON.stringify({
          title: topic.title,
          instructions: topic.practiceInstructions,
          code,
          output: output.slice(-4000),
        }),
        signal: AbortSignal.timeout(60000),
      });
    } catch {
      return res.status(503).json({ error: 'The hint service is not running.' });
    }
    const body = await reply.json().catch(() => ({}));
    if (!reply.ok) return res.status(503).json({ error: body.detail || 'The hint service could not answer.' });
    res.json({ hint: body.hint });
  }));

  return router;
}
