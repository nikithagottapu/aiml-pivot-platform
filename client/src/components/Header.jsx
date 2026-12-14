import { useEffect, useState } from 'react';

const initialTheme = () =>
  localStorage.getItem('theme') ?? (window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');

export default function Header({ user, onSignOut, onHome }) {
  const [theme, setTheme] = useState(initialTheme);

  useEffect(() => {
    document.documentElement.setAttribute('data-theme', theme);
  }, [theme]);

  function toggle() {
    const next = theme === 'dark' ? 'light' : 'dark';
    localStorage.setItem('theme', next);
    setTheme(next);
  }

  return (
    <header>
      <div className="brand"><h1><button type="button" className="brand-home" onClick={onHome}>UpshiftAI</button></h1></div>
      <div className="header-actions">
        <button className="icon-btn" onClick={toggle} title="Toggle light/dark theme" aria-label="Toggle light/dark theme">
          {theme === 'dark' ? '🌙' : '☀️'}
        </button>
        {user && (
          <>
            <div className="user-avatar" title={`${user.firstName} ${user.lastName}`}>
              {user.firstName.charAt(0).toUpperCase()}
            </div>
            <button className="link-btn" onClick={onSignOut}>Log out</button>
          </>
        )}
      </div>
    </header>
  );
}
