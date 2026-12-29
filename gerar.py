"""Calcula a renda deflacionada e gera o HTML animado e o CSV em saida/."""
import base64, csv, json, pathlib

RAIZ = pathlib.Path(__file__).parent
SAIDA = RAIZ / "saida"
SAIDA.mkdir(exist_ok=True)

def serie(nome):
    dados = json.loads((RAIZ / "data" / f"{nome}.json").read_text())
    return dados[0]["resultados"][0]["series"][0]["serie"]

desemp, renda, ipca = serie("desemp"), serie("renda"), serie("ipca")
BASE = float(ipca["202611"])

def real(nominal, meses):
    """Valor em reais de nov/2026, pelo IPCA médio dos meses do trimestre."""
    return round(nominal * BASE / (sum(float(ipca[m]) for m in meses) / len(meses)))

def presidente(ano, tri):
    """Quem ocupou o cargo na maior parte do trimestre."""
    if (ano, tri) <= (2016, 1): return "Dilma"
    if (ano, tri) <= (2018, 4): return "Temer"
    if (ano, tri) <= (2022, 4): return "Bolsonaro"
    return "Lula"

linhas = []
for k in sorted(desemp):
    if k > "202603":  # recorte da edição de 29/12/2026
        continue
    ano, tri = int(k[:4]), int(k[4:])
    nominal = int(renda[k])
    meses = [f"{ano}{m:02d}" for m in range(3 * tri - 2, 3 * tri + 1)]
    linhas.append({"q": f"{tri}º tri {ano}", "k": k, "u": float(desemp[k]), "nom": nominal,
                   "r": real(nominal, meses), "p": presidente(ano, tri)})

nominal = int(serie("m_renda")["202611"])
linhas.append({"q": "set–nov 2026", "k": "mov", "u": float(serie("m_desemp")["202611"]), "nom": nominal,
               "r": real(nominal, ["202609", "202610", "202611"]), "p": "Lula", "mov": True})

fotos = {n: "data:image/jpeg;base64," + base64.b64encode((RAIZ / "fotos" / f"{n.lower()}.jpg").read_bytes()).decode()
         for n in ["Dilma", "Temer", "Bolsonaro", "Lula"]}
for modelo, sufixo in [("template.html", ""), ("template_story.html", "_story")]:
    html = (RAIZ / modelo).read_text()
    html = html.replace("/*DATA*/", json.dumps(linhas, ensure_ascii=False)).replace("/*FOTOS*/", json.dumps(fotos))
    (SAIDA / f"desemprego_renda_brasil{sufixo}.html").write_text(html)

with open(SAIDA / "dados_desemprego_renda.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["Trimestre", "Presidente", "Desocupação (%)", "Renda nominal (R$)", "Renda real nov/2026 (R$)"])
    for r in linhas:
        w.writerow([r["q"], r["p"], str(r["u"]).replace(".", ","), r["nom"], r["r"]])
print("gerado em", SAIDA)
