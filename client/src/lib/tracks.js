export const TRACK_ICONS = {
  python: '🐍', ai: '🤖', ml: '📊', dl: '🧠',
  'prompt-engineering': '💬', genai: '✨', frameworks: '🧰', sql: '🗄️',
};
const COLORS = ['#2456e0', '#7c3aed', '#e0362e', '#0e9f6e', '#f59e0b', '#06b6d4', '#ec4899', '#64748b'];
export const trackColor = (i) => COLORS[i % COLORS.length];
export const doneCount = (track, completed) => track.topics.filter((t) => completed.has(t.key)).length;
