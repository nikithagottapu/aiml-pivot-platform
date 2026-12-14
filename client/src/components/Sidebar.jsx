import { TRACK_ICONS, trackColor, doneCount } from '../lib/tracks.js';

export default function Sidebar({ tracks, completed, openSlug, activeKey, onToggle, onSelect }) {
  return (
    <div className="side-card">
      {tracks.map((track, i) => {
        const open = track.slug === openSlug;
        return (
          <div key={track.slug} className={`track-item ${open ? 'expanded' : ''}`}>
            <div className={`track-row ${open ? 'active' : ''}`} onClick={() => onToggle(track.slug)}>
              <div className="track-icon" style={{ background: trackColor(i) }}>{TRACK_ICONS[track.slug] || '📘'}</div>
              <div className="track-name">{track.name}</div>
              <div className="track-pct">{Math.round((doneCount(track, completed) / (track.topics.length || 1)) * 100)}%</div>
              <div className="track-chevron">&#9656;</div>
            </div>
            <ul className="topic-list">
              {track.topics.map((t) => (
                <li key={t.key} className={t.key === activeKey ? 'active' : ''} onClick={() => onSelect(t.key)}>
                  {completed.has(t.key) && <span className="t-check">&#10003;</span>}
                  {t.order}. {t.title}
                </li>
              ))}
            </ul>
          </div>
        );
      })}
    </div>
  );
}
