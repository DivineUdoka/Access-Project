
let API_BASE = localStorage.getItem('api_base') || 'http://127.0.0.1:8000';
let API_KEY = localStorage.getItem('api_key') || '';

function setConfig(base, key) {
  API_BASE = base; API_KEY = key;
  localStorage.setItem('api_base', base);
  localStorage.setItem('api_key', key);
}

async function api(path, options={}) {
  const headers = Object.assign({'X-API-KEY': API_KEY}, options.headers || {});
  const res = await fetch(`${API_BASE}${path}`, { ...options, headers });
  if (!res.ok) throw new Error(await res.text());
  return res.json();
}

async function enrollPerson(payload) {
  return api('/enroll', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload)});
}

async function verify() {
  return api('/verify', { method: 'POST' });
}

async function listPeople() {
  return api('/people');
}

async function listLogs() {
  return api('/logs');
}

window.BioAPI = { setConfig, enrollPerson, verify, listPeople, listLogs };
