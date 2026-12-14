import { useState } from 'react';
import { fmtDate, streakLength } from '../lib/dates.js';

export default function ActivityCalendar({ activity }) {
  const today = new Date();
  const [month, setMonth] = useState(new Date(today.getFullYear(), today.getMonth(), 1));
  const shift = (delta) => setMonth(new Date(month.getFullYear(), month.getMonth() + delta, 1));
  const days = new Date(month.getFullYear(), month.getMonth() + 1, 0).getDate();
  const streak = streakLength(activity, today);

  return (
    <div className="side-card">
      <div className="widget-title">🔥 Activity</div>
      <div className="streak-line">
        {streak > 0
          ? <><b>{streak} day{streak === 1 ? '' : 's'}</b> streak — keep it going</>
          : 'No activity yet today — complete a topic to start a streak'}
      </div>
      <div className="cal-header">
        <button className="cal-arrow" onClick={() => shift(-1)} aria-label="Previous month">&lsaquo;</button>
        <span className="cal-month">{month.toLocaleString('en', { month: 'long', year: 'numeric' })}</span>
        <button className="cal-arrow" onClick={() => shift(1)} aria-label="Next month">&rsaquo;</button>
      </div>
      <div className="cal-grid">
        {['S', 'M', 'T', 'W', 'T', 'F', 'S'].map((d, i) => <div key={i} className="cal-wd">{d}</div>)}
        {Array.from({ length: month.getDay() }, (_, i) => <div key={`e${i}`} className="cal-day cal-empty" />)}
        {Array.from({ length: days }, (_, i) => {
          const date = new Date(month.getFullYear(), month.getMonth(), i + 1);
          const key = fmtDate(date);
          const isToday = key === fmtDate(today);
          const state = activity.has(key) ? 'cal-done' : !isToday && date < today ? 'cal-missed' : '';
          const kind = `${state} ${isToday ? 'cal-today' : ''}`;
          return <div key={key} className={`cal-day ${kind}`}>{i + 1}</div>;
        })}
      </div>
    </div>
  );
}
