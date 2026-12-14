import { useState } from 'react';
import { api } from '../lib/api.js';
import { fmtDate } from '../lib/dates.js';

export default function Quiz({ topicKey, index, item, onProgress }) {
  const [choice, setChoice] = useState(null);
  const [result, setResult] = useState(null);
  const [error, setError] = useState('');

  async function pick(value) {
    setChoice(value);
    setResult(null);
    setError('');
    try {
      const data = await api(`/topics/${topicKey}/quiz`, { method: 'POST', body: { question: index, choice: value, date: fmtDate() } });
      setResult(data);
      onProgress(data.progress);
    } catch (err) {
      setError(err.message);
    }
  }

  const mark = (i) => (result && i === choice ? (result.correct ? 'correct-pick' : 'wrong-pick') : '');

  return (
    <div className="quiz-question">
      <p className="q-text">{index + 1}. {item.q}</p>
      {item.options.map((option, i) => (
        <label key={i} className={`quiz-option ${mark(i)}`}>
          <input type="radio" name={`${topicKey}-${index}`} checked={choice === i} onChange={() => pick(i)} />
          <span>{option}</span>
        </label>
      ))}
      {result && (
        <div className={`quiz-feedback show ${result.correct ? 'correct' : 'wrong'}`}>
          {result.correct ? 'Correct! ' : 'Not quite. '}{result.explanation}
        </div>
      )}
      {error && <p className="error-text">{error}</p>}
    </div>
  );
}
