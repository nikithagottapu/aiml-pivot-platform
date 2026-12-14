// Runs learner code in the browser with Pyodide; nothing is executed on the server.
const BASE = 'https://cdn.jsdelivr.net/pyodide/v0.26.1/full/';
let ready;

function load() {
  ready ??= new Promise((resolve, reject) => {
    const script = document.createElement('script');
    script.src = `${BASE}pyodide.js`;
    script.onload = () => window.loadPyodide().then(resolve, reject);
    script.onerror = () => reject(new Error('Python runtime failed to load.'));
    document.head.appendChild(script);
  }).catch((err) => {
    ready = undefined;
    throw err;
  });
  return ready;
}

export async function runPython(code) {
  let output = '';
  try {
    const pyodide = await load();
    const collect = { batched: (s) => { output += `${s}\n`; } };
    pyodide.setStdout(collect);
    pyodide.setStderr(collect);
    await pyodide.loadPackagesFromImports(code);
    await pyodide.runPythonAsync(code);
    return output || '(no output)';
  } catch (err) {
    return `${output}Error:\n${err.message}`;
  }
}
