"""Foreground supervisor. Signal only children owned by this invocation."""
import os
from pathlib import Path
import signal
import socket
import subprocess
import sys

control = Path(".local/control.sock")
ports = [int(os.environ[f"PROK_{name}_PORT"]) for name in ("API", "WEB", "MONGO")]


def check():
    if len(set(ports)) != 3 or not all(1024 <= port <= 65535 for port in ports):
        sys.exit("Choose three distinct ports between 1024 and 65535")
    for name, port in zip(("API", "WEB"), ports):
        with socket.socket() as probe:
            probe.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            try:
                probe.bind(("127.0.0.1", port))
            except OSError:
                sys.exit(f"Port {port} unavailable. Set PROK_{name}_PORT to a free port.")


def stop():
    with socket.socket(socket.AF_UNIX) as client:
        client.settimeout(15)
        try:
            client.connect(str(control))
        except (FileNotFoundError, ConnectionRefusedError):
            return
        client.sendall(b"stop")
        client.recv(4)


def run():
    children = []
    api, web, _ = map(str, ports)
    if control.exists():
        with socket.socket(socket.AF_UNIX) as probe:
            try:
                probe.connect(str(control))
            except ConnectionRefusedError:
                control.unlink()
            else:
                sys.exit("PROK is already running")
    with socket.socket(socket.AF_UNIX) as server:
        server.bind(str(control))
        server.listen()
        server.settimeout(0.5)
        signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))
        try:
            children.append(subprocess.Popen([
                ".venv-foundation/bin/python", "-m", "uvicorn", "app.main:app",
                "--host", "127.0.0.1", "--port", api], cwd="backend"))
            children.append(subprocess.Popen([
                "node", "node_modules/vite/bin/vite.js", "--host", "127.0.0.1",
                "--port", web, "--strictPort"], cwd="web"))
            while all(child.poll() is None for child in children):
                try:
                    conn, _ = server.accept()
                    conn.settimeout(1)
                    if conn.recv(4) == b"stop":
                        return
                    conn.close()
                except TimeoutError:
                    continue
            sys.exit("A PROK process exited unexpectedly")
        except KeyboardInterrupt:
            pass
        finally:
            for child in children:
                if child.poll() is None:
                    child.terminate()
            for child in children:
                try:
                    child.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    child.kill()
                    child.wait()
            control.unlink(missing_ok=True)


if __name__ == "__main__":
    {"check": check, "stop": stop, "run": run}[sys.argv[1]]()
