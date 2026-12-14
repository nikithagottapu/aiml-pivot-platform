import { trackColor, doneCount } from '../lib/tracks.js';

function Ring({ percent, size = 46, stroke = 5 }) {
  const radius = (size - stroke) / 2;
  const circumference = 2 * Math.PI * radius;
  const common = { cx: size / 2, cy: size / 2, r: radius, fill: 'none', strokeWidth: stroke };
  return (
    <svg width={size} height={size} viewBox={`0 0 ${size} ${size}`}>
      <circle {...common} stroke="var(--border)" />
      <circle {...common} stroke="var(--accent)" strokeLinecap="round" strokeDasharray={circumference}
        strokeDashoffset={circumference * (1 - percent / 100)} transform={`rotate(-90 ${size / 2} ${size / 2})`} />
    </svg>
  );
}

export default function ProgressPanel({ tracks, completed }) {
  const total = tracks.reduce((sum, t) => sum + t.topics.length, 0);
  const done = tracks.reduce((sum, t) => sum + doneCount(t, completed), 0);
  return (
    <div className="side-card">
      <div className="widget-title">📈 Your progress</div>
      <div className="overall-ring-row">
        <Ring percent={total ? (done / total) * 100 : 0} />
        <div className="ring-text">
          <span className="ring-frac">{done} / {total}</span>
          <span className="ring-caption">Topics done</span>
        </div>
      </div>
      <div className="track-legend">
        {tracks.map((track, i) => (
          <div className="track-legend-row" key={track.slug}>
            <span className="legend-dot" style={{ background: trackColor(i) }} />
            <span className="legend-name">{track.name}</span>
            <span className="legend-frac">{doneCount(track, completed)}/{track.topics.length}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
