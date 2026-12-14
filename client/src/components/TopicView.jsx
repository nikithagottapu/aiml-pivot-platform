import Practice from './Practice.jsx';
import Quiz from './Quiz.jsx';

export default function TopicView({ topic, completed, onToggleComplete, onProgress }) {
  return (
    <>
      <h2>{topic.title}{completed && <span className="topic-check">✓ Completed</span>}</h2>
      {/* Diagrams come from the repo's own content file, never from users. */}
      {topic.diagramSvg && <div className="diagram-wrap" dangerouslySetInnerHTML={{ __html: topic.diagramSvg }} />}
      {`${topic.theory}\n\n${topic.explanation}`.split(/\n\n+/).map((text, i) => <p key={i}>{text}</p>)}
      {topic.exampleCode && <pre className="code-block">{topic.exampleCode}</pre>}

      <label className="complete-toggle">
        <input type="checkbox" checked={completed} onChange={(e) => onToggleComplete(e.target.checked)} />
        Mark this topic as complete
      </label>

      {topic.practiceInstructions && topic.starterCode && <Practice topic={topic} />}

      <div className="section-divider"><h3>Quiz</h3></div>
      {topic.quiz.map((item, i) => (
        <Quiz key={i} topicKey={topic.key} index={i} item={item} onProgress={onProgress} />
      ))}
    </>
  );
}
