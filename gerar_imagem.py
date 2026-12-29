"""Gera ilustracao.png (3840×2160) com o último quadro da animação."""
import base64, http.server, os, pathlib, shutil, subprocess, sys, tempfile, threading

RAIZ = pathlib.Path(__file__).parent
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
CAPTURA = """<script>
const espera = setInterval(() => {
  if (Object.keys(imgs).length < 4 || !Object.values(imgs).every(i => i.complete)) return;
  clearInterval(espera);
  cv.width = 3840; cv.height = 2160; g.setTransform(2, 0, 0, 2, 0, 0); draw(N - 1);
  fetch('/png', {method: 'POST', body: cv.toDataURL('image/png')});
}, 200);
</script></body>"""
HTML = (RAIZ / "saida" / "desemprego_renda_brasil.html").read_text().replace("</body>", CAPTURA).encode()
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
        dados = self.rfile.read(int(self.headers["Content-Length"]))
        (RAIZ / "ilustracao.png").write_bytes(base64.b64decode(dados.split(b",", 1)[1]))
        self.send_response(200)
        self.end_headers()
        pronto.set()

servidor = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Servidor)
threading.Thread(target=servidor.serve_forever, daemon=True).start()
perfil = tempfile.mkdtemp()
chrome = subprocess.Popen(
    [CHROME, "--headless=new", f"--user-data-dir={perfil}", "--no-first-run",
     f"http://127.0.0.1:{servidor.server_port}/?t=59"],
    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
ok = pronto.wait(60)
chrome.terminate()
chrome.wait()
shutil.rmtree(perfil, ignore_errors=True)  # o Chrome pode ainda estar gravando no perfil
servidor.shutdown()
sys.exit(0 if ok else "o Chrome não devolveu a imagem em 60 s")
