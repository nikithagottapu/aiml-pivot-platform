// Runs a command with the project's virtualenv Python on any OS: node scripts/python.js <args>
const { spawn, spawnSync } = require('node:child_process');
const fs = require('node:fs');
const path = require('node:path');

const cwd = path.join(__dirname, '..', 'python');
const venvPython = path.join(cwd, 'venv', ...(process.platform === 'win32' ? ['Scripts', 'python.exe'] : ['bin', 'python']));
const args = process.argv.slice(2);

if (args[0] === 'setup') {
  if (!fs.existsSync(venvPython)) {
    const made = spawnSync(process.platform === 'win32' ? 'python' : 'python3', ['-m', 'venv', 'venv'], { cwd, stdio: 'inherit' });
    if (made.status !== 0) process.exit(1);
  }
  args.splice(0, 1, '-m', 'pip', 'install', '-r', 'requirements-dev.txt');
}

spawn(venvPython, args, { cwd, stdio: 'inherit' }).on('exit', (code) => process.exit(code ?? 1));
