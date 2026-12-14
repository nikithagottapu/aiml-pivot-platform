import { useEffect, useState } from 'react';
import { api, hasToken, setToken, onSessionExpired } from './lib/api.js';
import Header from './components/Header.jsx';
import AuthPage from './pages/AuthPage.jsx';
import LearnPage from './pages/LearnPage.jsx';

export default function App() {
  const [user, setUser] = useState(null);
  const [checking, setChecking] = useState(hasToken());
  const [error, setError] = useState('');
  const [homeRequest, setHomeRequest] = useState(0);

  useEffect(() => {
    onSessionExpired(() => setUser(null));
    if (!hasToken()) return;
    api('/me')
      .then((data) => setUser(data.user))
      .catch((err) => setError(err.message))
      .finally(() => setChecking(false));
  }, []);

  function signIn({ token, user }) {
    setToken(token);
    setError('');
    setUser(user);
  }

  function signOut() {
    setToken(null);
    setUser(null);
  }

  return (
    <>
      <Header user={user} onSignOut={signOut} onHome={() => setHomeRequest((n) => n + 1)} />
      {checking ? <p className="auth-card">Loading...</p>
        : user ? <LearnPage homeRequest={homeRequest} />
        : <AuthPage onSignedIn={signIn} initialError={error} />}
    </>
  );
}
