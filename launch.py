"""Create an isolated environment on first run and open a local browser."""
import hashlib
import os
from pathlib import Path
import socket
import subprocess
import sys
import time
import urllib.request
import venv
import webbrowser

ROOT = Path(__file__).resolve().parent

def main():
    if sys.version_info < (3, 10):
        raise SystemExit('Python 3.10 or newer is required. Install it from python.org.')
    os.chdir(ROOT)
    envdir = ROOT / '.venv'
    python = envdir / ('Scripts/python.exe' if os.name == 'nt' else 'bin/python')
    if not python.exists():
        print('Creating local Python environment...', flush=True)
        venv.EnvBuilder(with_pip=True).create(envdir)
    marker = envdir / 'career-agent-requirements.sha256'
    digest = hashlib.sha256((ROOT / 'requirements.txt').read_bytes()).hexdigest()
    if not marker.exists() or marker.read_text().strip() != digest:
        print('Installing dependencies (internet required for first launch)...', flush=True)
        subprocess.check_call([str(python), '-m', 'pip', 'install', '-r', 'requirements.txt'])
        marker.write_text(digest)
    env = os.environ.copy()
    config = ROOT / 'config.env'
    if config.exists():
        for line in config.read_text(encoding='utf-8').splitlines():
            k, sep, value = line.strip().partition('=')
            if sep and k in {'LLM_BASE_URL','LLM_MODEL','LLM_API_KEY','ADZUNA_APP_ID','ADZUNA_APP_KEY'} and value.strip():
                env[k] = value.strip().strip('"').strip("'")
    with socket.socket() as sock:
        sock.bind(('127.0.0.1', 0)); port = sock.getsockname()[1]
    env['PORT'] = str(port)
    url = f'http://127.0.0.1:{port}'
    process = subprocess.Popen([str(python), str(ROOT / 'app.py')], env=env)
    try:
        for _ in range(100):
            if process.poll() is not None: raise RuntimeError('Local server failed to start.')
            try:
                with urllib.request.urlopen(url + '/api/config', timeout=0.5) as r:
                    if r.status == 200: break
            except OSError: time.sleep(.1)
        else: raise RuntimeError('Local server did not become ready.')
        print(f'Open {url} in your browser. Keep this window open. Press Ctrl+C to stop.', flush=True)
        webbrowser.open(url)
        process.wait()
    except KeyboardInterrupt:
        pass
    finally:
        if process.poll() is None:
            process.terminate()
            try: process.wait(timeout=5)
            except subprocess.TimeoutExpired: process.kill(); process.wait()

if __name__ == '__main__':
    main()
