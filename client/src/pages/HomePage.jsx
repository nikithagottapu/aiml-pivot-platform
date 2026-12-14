import { TRACK_ICONS, trackColor } from '../lib/tracks.js';

export default function HomePage({ tracks, onPick }) {
  return (
    <>
      <div className="content-card">
        <h2>Welcome to UpshiftAI 👋</h2>
        <p>Your all-in-one platform for learning and upskilling in AI.</p>
        <p>From your first line of Python to building with large language models, it's all here. You've already taken the first step by showing up.</p>
        <p>AI is changing how work gets done, and you can be one of the people building it. As you learn here, you'll lay the groundwork for roles such as AI Engineer, Generative AI Developer, Machine Learning Engineer, Data Scientist, Data Analyst and Python Developer.</p>
        <p>You don't need to know everything today. Pick one topic that makes you curious, try the code yourself and come back tomorrow for the next. Small steps add up faster than you think.</p>
        <p>So, what would you like to learn first?</p>
      </div>
      <div className="home-cards">
        {tracks.map((track, i) => (
          <button type="button" className="home-card" key={track.slug} onClick={() => onPick(track)}>
            <span className="track-icon" style={{ background: trackColor(i) }}>{TRACK_ICONS[track.slug] || '📘'}</span>
            {track.name}
          </button>
        ))}
      </div>
    </>
  );
}
