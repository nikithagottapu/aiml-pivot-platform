// Local calendar date, so streaks follow the learner's own midnight.
export function fmtDate(d = new Date()) {
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
}

export function streakLength(activity, today = new Date()) {
  let streak = 0;
  const cursor = new Date(today);
  while (activity.has(fmtDate(cursor))) {
    streak++;
    cursor.setDate(cursor.getDate() - 1);
  }
  return streak;
}
