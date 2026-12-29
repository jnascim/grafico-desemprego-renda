"""Grava a animação em MP4 usando o Google Chrome sem janela."""
import http.server, os, pathlib, shutil, subprocess, sys, tempfile, threading

SAIDA = pathlib.Path(__file__).parent / "saida"
NOME = "desemprego_renda_brasil" + ("_story" if "story" in sys.argv[1:] else "")  # story = vertical 9:16
HTML = (SAIDA / f"{NOME}.html").read_bytes()
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
pronto = threading.Event()

class Servidor(http.server.BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(HTML)

    def do_POST(self):
        video = self.rfile.read(int(self.headers["Content-Length"]))
        extensao = "mp4" if video[4:8] == b"ftyp" else "webm"
        (SAIDA / f"{NOME}.{extensao}").write_bytes(video)
        self.send_response(200)
        self.end_headers()
        pronto.set()

servidor = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Servidor)
threading.Thread(target=servidor.serve_forever, daemon=True).start()
perfil = tempfile.mkdtemp()
chrome = subprocess.Popen(
    [CHROME, "--headless=new", f"--user-data-dir={perfil}", "--no-first-run",
     "--window-size=1920,1400", "--autoplay-policy=no-user-gesture-required",
     f"http://127.0.0.1:{servidor.server_port}/?auto=1"],
    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
ok = pronto.wait(150)
chrome.terminate()
chrome.wait()
shutil.rmtree(perfil, ignore_errors=True)  # o Chrome pode ainda estar gravando no perfil
servidor.shutdown()
sys.exit(0 if ok else "o Chrome não devolveu o vídeo em 150 s")
