"""Запуск учебного проекта из Visual Studio или по двойному щелчку."""
import os
import subprocess
import sys
import webbrowser
from pathlib import Path
from socketserver import ThreadingMixIn
from wsgiref.simple_server import WSGIServer, make_server

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)
python = ROOT / ".venv" / "Scripts" / "python.exe"


class LocalServer(ThreadingMixIn, WSGIServer):
    daemon_threads = True


def start():
    if not python.exists():
        subprocess.check_call([sys.executable, "-m", "venv", ".venv"])
    if Path(sys.executable).resolve() != python.resolve():
        return subprocess.call([str(python), __file__])

    try:
        import django
    except ImportError:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        import django

    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "cinema.settings")
    django.setup()
    from django.contrib.staticfiles.handlers import StaticFilesHandler
    from cinema.wsgi import application

    # Порт выбирает Windows, поэтому другой открытый проект не помешает запуску.
    with make_server("127.0.0.1", 0, StaticFilesHandler(application), LocalServer) as server:
        url = f"http://127.0.0.1:{server.server_port}/"
        print(f"Кинотеатр открыт по адресу {url}", flush=True)
        print("Для остановки нажмите Ctrl+C.", flush=True)
        webbrowser.open(url)
        server.serve_forever()


if __name__ == "__main__":
    try:
        sys.exit(start())
    except KeyboardInterrupt:
        pass
