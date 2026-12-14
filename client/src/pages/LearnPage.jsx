import { useEffect, useState } from 'react';
import { api } from '../lib/api.js';
import { fmtDate } from '../lib/dates.js';
import Sidebar from '../components/Sidebar.jsx';
import HomePage from './HomePage.jsx';
import TopicView from '../components/TopicView.jsx';
import ProgressPanel from '../components/ProgressPanel.jsx';
import ActivityCalendar from '../components/ActivityCalendar.jsx';

export default function LearnPage({ homeRequest }) {
  const [tracks, setTracks] = useState(null);
  const [progress, setProgress] = useState(null);
  const [topicKey, setTopicKey] = useState(null);
  const [openSlug, setOpenSlug] = useState(null);
  const [topic, setTopic] = useState(null);
  const [error, setError] = useState('');

  useEffect(() => {
    Promise.all([api('/tracks'), api('/progress')])
      .then(([content, saved]) => {
        if (!content.tracks.length) throw new Error('No content yet. Run python/load_content.py.');
        setTracks(content.tracks);
        setProgress(saved);
      })
      .catch((err) => setError(err.message));
  }, []);

  useEffect(() => {
    setTopicKey(null);
    setOpenSlug(null);
  }, [homeRequest]);

  useEffect(() => {
    if (!topicKey) return undefined;
    let current = true;
    setError('');
    api(`/topics/${topicKey}`)
      .then((data) => current && setTopic(data.topic))
      .catch((err) => current && setError(err.message));
    return () => { current = false; };
  }, [topicKey]);

  if (!tracks) return <p className="auth-card">{error || 'Loading topics...'}</p>;

  const completed = new Set(progress.completed);
  const track = tracks.find((t) => t.topics.some((p) => p.key === topicKey));
  const index = track?.topics.findIndex((p) => p.key === topicKey);

  async function setCompleted(key, value) {
    try {
      setProgress(await api(`/progress/${key}`, { method: 'PUT', body: { completed: value, date: fmtDate() } }));
    } catch (err) {
      setError(err.message);
    }
  }

  return (
    <div className={track ? 'layout' : 'layout layout-home'}>
      {track && (
        <aside className="sidebar-left">
          <Sidebar
            tracks={tracks}
            completed={completed}
            openSlug={openSlug}
            activeKey={topicKey}
            onToggle={(slug) => setOpenSlug(slug === openSlug ? null : slug)}
            onSelect={setTopicKey}
          />
        </aside>
      )}
      <main>
        {!track ? (
          <HomePage tracks={tracks} onPick={(t) => { setOpenSlug(t.slug); setTopicKey(t.topics[0].key); }} />
        ) : (
          <>
            <div className="crumb-bar">
              <div className="crumb-left">
                <span className="crumb-track">{track.name}</span> &nbsp;/&nbsp; Topic {index + 1} of {track.topics.length}
              </div>
              <div className="crumb-nav">
                <button className="crumb-btn" disabled={index === 0} onClick={() => setTopicKey(track.topics[index - 1].key)}>
                  &larr; Prev
                </button>
                <button className="crumb-btn" disabled={index === track.topics.length - 1} onClick={() => setTopicKey(track.topics[index + 1].key)}>
                  Next &rarr;
                </button>
              </div>
            </div>
            {error && <p className="error-text">{error}</p>}
            <div className="content-card">
              {topic?.key === topicKey ? (
                <TopicView
                  key={topic.key}
                  topic={topic}
                  completed={completed.has(topic.key)}
                  onToggleComplete={(value) => setCompleted(topic.key, value)}
                  onProgress={setProgress}
                />
              ) : <p>Loading...</p>}
            </div>
          </>
        )}
      </main>
      <aside className="sidebar-right">
        <ProgressPanel tracks={tracks} completed={completed} />
        <ActivityCalendar activity={new Set(progress.activityDates)} />
      </aside>
    </div>
  );
}
