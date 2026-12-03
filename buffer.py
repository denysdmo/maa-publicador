"""Reels também no TikTok e no YouTube Shorts, pelo Buffer (03/12/2026).
Chamado pelo publicador.py DEPOIS que o reel saiu no Instagram. Se falhar, o Instagram não é afetado.
Uso: python buffer.py <video.mp4> [--legenda arquivo.txt]
Segredo: BUFFER_TOKEN (chave da API do Buffer, com assets:write, assets:read e posts:write).
Opcionais: BUFFER_TIKTOK_ID e BUFFER_YOUTUBE_ID (id dos canais); sem eles, acha pelo serviço do canal.
"""
import base64, datetime, json, os, re, sys, time, urllib.error, urllib.request

API = "https://api.buffer.com"
UPLOAD = "https://uploads.buffer.com/uploads"
TOKEN = os.environ.get("BUFFER_TOKEN", "")
LIMITE_TIKTOK = 2200
LIMITE_TITULO_YT = 100


def http(url, dados=None, cab=None, metodo="POST"):
    req = urllib.request.Request(url, data=dados, method=metodo, headers={"Authorization": "Bearer " + TOKEN, **(cab or {})})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return r.status, json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        corpo = e.read().decode("utf-8", "replace")[:300]
        raise RuntimeError(f"HTTP {e.code} em {url}: {corpo}")


def gql(query, variaveis=None):
    _, r = http(API, json.dumps({"query": query, "variables": variaveis or {}}).encode(), {"Content-Type": "application/json"})
    if r.get("errors"):
        raise RuntimeError("Buffer: " + "; ".join(e.get("message", "?") for e in r["errors"]))
    return r["data"]


def organizacao():
    orgs = gql("query { account { organizations { id } } }")["account"]["organizations"]
    if not orgs:
        raise RuntimeError("conta do Buffer sem organização")
    return orgs[0]["id"]


def canais(org):
    lista = gql("query($o: OrganizationId!) { channels(input: {organizationId: $o}) { id name service } }", {"o": org})["channels"]
    def acha(env, palavra):
        if os.environ.get(env):
            return os.environ[env]
        c = next((c for c in lista if palavra in str(c["service"]).lower()), None)
        return c and c["id"]
    return {"tiktok": acha("BUFFER_TIKTOK_ID", "tiktok"), "youtube": acha("BUFFER_YOUTUBE_ID", "youtube")}


def sobe_video(caminho, org):
    """Upload direto do arquivo (até 100 MB numa requisição só) e espera o Buffer processar."""
    dados = open(caminho, "rb").read()
    meta = lambda s: base64.b64encode(s.encode()).decode()
    _, asset = http(UPLOAD, dados, {
        "Tus-Resumable": "1.0.0", "Content-Type": "application/offset+octet-stream", "Upload-Length": str(len(dados)),
        "Upload-Metadata": f"filename {meta(os.path.basename(caminho))},organizationId {meta(org)}",
    })
    aid, espera = asset["id"], 5
    for _ in range(20):
        if asset.get("status") == "ready":
            return aid
        if asset.get("status") == "failed":
            raise RuntimeError("Buffer não conseguiu processar o vídeo")
        time.sleep(espera)
        espera = min(espera * 2, 60)
        nos = gql("query($o: OrganizationId!, $i: [AssetId!]!) { assets(input: {organizationId: $o, ids: $i}) { edges { node { id status } } } }",
                  {"o": org, "i": [aid]})["assets"]["edges"]
        asset = nos[0]["node"] if nos else {}
    raise RuntimeError("o vídeo demorou demais para ficar pronto no Buffer")


def titulo_youtube(legenda):
    primeira = re.split(r"(?<=[.?!])\s|\n", legenda.strip(), maxsplit=1)[0].strip() or "Arrais-Amador"
    sufixo = " #Shorts"
    if len(primeira) + len(sufixo) > LIMITE_TITULO_YT:
        primeira = primeira[: LIMITE_TITULO_YT - len(sufixo) - 1].rstrip() + "…"
    return primeira + sufixo


def posta(canal, rede, asset, legenda):
    quando = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(minutes=3)).strftime("%Y-%m-%dT%H:%M:%S.000Z")
    entrada = {"channelId": canal, "schedulingType": "automatic", "mode": "customScheduled", "dueAt": quando,
               "assets": [{"video": {"id": asset}}]}
    if rede == "tiktok":
        entrada["text"] = legenda[:LIMITE_TIKTOK]
        entrada["metadata"] = {"tiktok": {"isAiGenerated": False}}
    else:
        entrada["text"] = legenda + "\n\n#Shorts"
        entrada["metadata"] = {"youtube": {"title": titulo_youtube(legenda), "categoryId": "27", "madeForKids": False, "type": "short"}}
    r = gql("""mutation($i: CreatePostInput!) { createPost(input: $i) {
                 ... on PostActionSuccess { post { id } }
                 ... on MutationError { message } } }""", {"i": entrada})["createPost"]
    r = r[0] if isinstance(r, list) else r
    if r.get("message"):
        raise RuntimeError(r["message"])
    return r["post"]["id"]


def main():
    args = sys.argv[1:]
    legenda = ""
    if "--legenda" in args:
        i = args.index("--legenda")
        legenda = open(args[i + 1], encoding="utf-8").read().strip()
        del args[i:i + 2]
    if not TOKEN:
        print("buffer: sem BUFFER_TOKEN, pulei")
        return 0
    org = organizacao()
    ids = canais(org)
    asset = sobe_video(args[0], org)
    falhou = False
    for rede in ("tiktok", "youtube"):
        if not ids[rede]:
            print(f"buffer: canal {rede} não conectado no Buffer, pulei")
            continue
        try:
            print(f"buffer: {rede} agendado (post {posta(ids[rede], rede, asset, legenda)})")
        except Exception as e:
            falhou = True
            print(f"buffer: {rede} falhou: {e}")
    return 1 if falhou else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:
        print(f"buffer: falhou: {e}")
        sys.exit(1)
