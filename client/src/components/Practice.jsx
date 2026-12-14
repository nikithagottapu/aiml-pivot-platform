import { useState } from 'react';
import { runPython } from '../lib/python.js';

export default function Practice({ topic }) {
  const [code, setCode] = useState(topic.starterCode);
  const [output, setOutput] = useState('');
  const [showHint, setShowHint] = useState(false);
  const [busy, setBusy] = useState(false);

  async function run() {
    setBusy(true);
    setOutput(await runPython(code));
    setBusy(false);
  }

  return (
    <>
      <div className="section-divider"><h3>Practice</h3></div>
      <p className="practice-instructions">{topic.practiceInstructions}</p>
      <textarea className="code-editor" aria-label="Your code" spellCheck={false} value={code} onChange={(e) => setCode(e.target.value)} />
      <div className="btn-row">
        <button className="action-btn" onClick={run} disabled={busy}>{busy ? 'Running...' : 'Run code'}</button>
        <button className="action-btn secondary" onClick={() => setShowHint(true)}>Get a hint</button>
        <button className="action-btn secondary" onClick={() => setCode(topic.solutionCode)}>Show solution</button>
      </div>
      {showHint && <p className="hint-box">{topic.hint}</p>}
      <pre className="output-box">{output || 'Output will appear here.'}</pre>
    </>
  );
}
