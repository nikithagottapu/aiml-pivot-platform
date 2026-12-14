import { useState } from 'react';
import { api } from '../lib/api.js';

const ROLES = [
  ['student', 'Student'],
  ['working_professional', 'Working professional'],
  ['learning_enthusiast', 'Learning enthusiast'],
];

export default function AuthPage({ onSignedIn, initialError }) {
  const [mode, setMode] = useState('signup'); // signup | login
  const [step, setStep] = useState('details'); // details | code
  const [form, setForm] = useState({ firstName: '', lastName: '', email: '', role: 'student', otp: '' });
  const [error, setError] = useState(initialError);
  const [busy, setBusy] = useState(false);

  const field = (name) => ({
    value: form[name],
    required: true,
    onChange: (e) => setForm({ ...form, [name]: e.target.value }),
  });

  async function submit(e) {
    e.preventDefault();
    setBusy(true);
    setError('');
    const { otp, ...details } = form;
    try {
      if (step === 'code') {
        onSignedIn(await api('/auth/verify-otp', { method: 'POST', body: { email: form.email, otp: otp.trim() } }));
        return;
      }
      if (mode === 'signup') await api('/auth/signup', { method: 'POST', body: details });
      else await api('/auth/request-otp', { method: 'POST', body: { email: form.email } });
      setStep('code');
    } catch (err) {
      setError(err.message);
    }
    setBusy(false);
  }

  function switchMode(next) {
    setMode(next);
    setStep('details');
    setError('');
  }

  return (
    <form className="content-card auth-card" onSubmit={submit}>
      <h2>{mode === 'signup' ? 'Create your account' : 'Log in'}</h2>
      {step === 'details' ? (
        <>
          {mode === 'signup' && (
            <>
              <input placeholder="First name" aria-label="First name" {...field('firstName')} />
              <input placeholder="Last name" aria-label="Last name" {...field('lastName')} />
              <select aria-label="I am a" {...field('role')}>
                {ROLES.map(([value, label]) => <option key={value} value={value}>{label}</option>)}
              </select>
            </>
          )}
          <input type="email" placeholder="Email" aria-label="Email" {...field('email')} />
        </>
      ) : (
        <>
          <p>Enter the 6-digit code sent to {form.email}.</p>
          <input inputMode="numeric" placeholder="Code" aria-label="Code" autoFocus {...field('otp')} />
        </>
      )}
      {error && <p className="error-text">{error}</p>}
      <button className="action-btn" disabled={busy}>
        {step === 'code' ? 'Verify' : 'Send me a code'}
      </button>
      {step === 'code' && (
        <button type="button" className="link-btn" onClick={() => setStep('details')}>Start again</button>
      )}
      <button type="button" className="link-btn" onClick={() => switchMode(mode === 'signup' ? 'login' : 'signup')}>
        {mode === 'signup' ? 'I already have an account' : 'Create a new account'}
      </button>
    </form>
  );
}
