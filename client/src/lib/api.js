let token = localStorage.getItem('token');
let onExpired = () => {};

export const hasToken = () => !!token;
export const onSessionExpired = (fn) => { onExpired = fn; };
export function setToken(value) {
  token = value;
  if (value) localStorage.setItem('token', value);
  else localStorage.removeItem('token');
}

export async function api(path, { method = 'GET', body } = {}) {
  const res = await fetch(`/api${path}`, {
    method,
    headers: {
      ...(body && { 'content-type': 'application/json' }),
      ...(token && { authorization: `Bearer ${token}` }),
    },
    body: body && JSON.stringify(body),
  }).catch(() => { throw new Error('Cannot reach the server.'); });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    if (res.status === 401 && token && !path.startsWith('/auth')) {
      setToken(null);
      onExpired();
    }
    throw new Error(data.error || 'Cannot reach the server.');
  }
  return data;
}
