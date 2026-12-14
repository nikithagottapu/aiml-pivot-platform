import { useState } from 'react';
import { api } from '../lib/api.js';
import { runPython } from '../lib/python.js';

export default function Practice({ topic }) {
  const [code, setCode] = useState(topic.starterCode);
  const [output, setOutput] = useState('');
  const [hint, setHint] = useState('');
  const [busy, setBusy] = useState('');

  async function run() {
    setBusy('run');
    setOutput(await runPython(code));
    setBusy('');
  }

  async function askHint() {
    setBusy('hint');
    try {
      const data = await api(`/topics/${topic.key}/hint`, { method: 'POST', body: { code, output: output.slice(-4000) } });
      setHint(data.hint);
    } catch (err) {
      setHint(err.message);
    }
    setBusy('');
  }

  return (
    <>
      <div className="section-divider"><h3>Practice</h3></div>
      <p className="practice-instructions">{topic.practiceInstructions}</p>
      <textarea className="code-editor" aria-label="Your code" spellCheck={false} value={code} onChange={(e) => setCode(e.target.value)} />
      <div className="btn-row">
        <button className="action-btn" onClick={run} disabled={!!busy}>{busy === 'run' ? 'Running...' : 'Run code'}</button>
        <button className="action-btn secondary" onClick={askHint} disabled={!!busy}>{busy === 'hint' ? 'Thinking...' : 'Get a hint'}</button>
        <button className="action-btn secondary" onClick={() => setCode(topic.solutionCode)}>Show solution</button>
      </div>
      {hint && <p className="hint-box">{hint}</p>}
      <pre className="output-box">{output || 'Output will appear here.'}</pre>
    </>
  );
}
