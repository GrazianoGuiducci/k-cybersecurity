#!/usr/bin/env python3
"""Che cosa è cambiato dentro le app AI installate su questo computer.
What changed inside the AI apps installed on this computer.

K-Cybersecurity - https://github.com/GrazianoGuiducci/k-cybersecurity
Termini d'uso / terms of use: file LICENSE.

    python sorveglia.py              (italiano)
    python sorveglia.py --lang en    (English)

Legge soltanto i file delle app e non invia nulla in rete. La prima volta
fotografa; dalla seconda dice che cosa è comparso: versione, file nuovi o
cambiati, contenuti che non si possono leggere, indirizzi di rete mai visti.
Vede quello che sta sul disco: ciò che un'app scarica mentre gira, o che il
fornitore fa sui propri server, qui non compare.

It only reads the apps' files and sends nothing over the network. The first run
takes a picture; later runs report what appeared. It sees what is on disk, not
what an app downloads while running or what the vendor does on its servers.
"""
import argparse
import contextlib
import datetime as dt
import gzip
import hashlib
import io
import json
import math
import os
import re
import struct
import subprocess
import sys
import traceback
import zlib
from collections import Counter
from pathlib import Path

NOMI_APPX = ("Claude", "OpenAI", "ChatGPT", "Codex", "Antigravity", "Gemini", "Copilot")
PROGRAMMI = ("AnthropicClaude", "Programs/Antigravity", "Programs/cursor", "Programs/ChatGPT",
             "Programs/Codex", "OpenAI")
# Codice che le app scaricano ed eseguono fuori dalla propria installazione.
SCARICATO = (("codex-plugin", "~/.codex/plugins"), ("codex-sandbox-bin", "~/.codex/.sandbox-bin"),
             ("claude-code", "$APPDATA/Claude/claude-code"), ("claude-plugin", "~/.claude/plugins"))
CODICE = {".js", ".cjs", ".mjs", ".ts", ".py", ".ps1", ".sh", ".cmd", ".bat", ".exe", ".dll", ".node", ".wasm"}
MASSIMO_CONSERVATO = 40 * 1024 * 1024
APP_MAC = ("Claude", "ChatGPT", "Codex", "Antigravity", "Cursor", "Copilot", "Gemini")

TESTI = {
    "it": {
        "non_letti": "non letti", "prima": "prima fotografia: da qui in poi si vede che cosa cambia",
        "gia": "già presenti e illeggibili", "versione": "versione", "uguale": "nessuna differenza", "uguale_letti": "nessuna differenza nei file letti; non letti {n}",
        "conta": "file nuovi {n}, tolti {t}, cambiati {c}", "guarda": "DA GUARDARE, contenuto illeggibile comparso ora",
        "indirizzi": "indirizzi di rete mai visti prima", "nuovi": "file nuovi", "altri": "… e altri {n}",
        "codice": "codice cambiato", "sparite": "DA GUARDARE, app viste prima e ora non trovate",
        "indirizzi_g": "DA GUARDARE, indirizzi di rete mai visti prima", "illeggibili_n": "DA GUARDARE, file che non si riesce più a leggere",
        "byte": "byte", "nessuna_app": "Nessuna app trovata: indicala con --app NOME=CARTELLA.",
        "salvate": "Fotografie salvate in {d} (contengono i percorsi del tuo computer: non pubblicarle).",
    },
    "en": {
        "non_letti": "could not read", "prima": "first picture: from now on changes are visible",
        "gia": "already there and unreadable", "versione": "version", "uguale": "no difference", "uguale_letti": "no difference in the files read; not read {n}",
        "conta": "files added {n}, removed {t}, changed {c}", "guarda": "LOOK AT THIS, unreadable content that just appeared",
        "indirizzi": "network addresses never seen before", "nuovi": "new files", "altri": "… and {n} more",
        "codice": "code changed", "sparite": "LOOK AT THIS, apps seen before and now missing",
        "indirizzi_g": "LOOK AT THIS, network addresses never seen before", "illeggibili_n": "LOOK AT THIS, files that can no longer be read",
        "byte": "bytes", "nessuna_app": "No app found: point to one with --app NAME=FOLDER.",
        "salvate": "Pictures saved in {d} (they contain paths from your computer: do not publish them).",
    },
}

# Formati compressi per natura: sono "illeggibili" senza essere sospetti,
# purché l'inizio del file corrisponda al formato che l'estensione dichiara.
FIRME = {
    ".png": (b"\x89PNG",), ".jpg": (b"\xff\xd8\xff",), ".jpeg": (b"\xff\xd8\xff",),
    ".gif": (b"GIF8",), ".webp": (b"RIFF",), ".wav": (b"RIFF",), ".zip": (b"PK",),
    ".nupkg": (b"PK",), ".docx": (b"PK",), ".xlsx": (b"PK",), ".gz": (b"\x1f\x8b",),
    ".tgz": (b"\x1f\x8b",), ".woff": (b"wOFF",), ".woff2": (b"wOF2",),
    ".ogg": (b"OggS",), ".mp3": (b"ID3", b"\xff\xfb", b"\xff\xf3"), ".7z": (b"7z\xbc\xaf",),
    ".xz": (b"\xfd7zXZ",), ".zst": (b"\x28\xb5\x2f\xfd",), ".icns": (b"icns",),
    ".ico": (b"\x00\x00\x01\x00",), ".skill": (b"PK",), ".pfb": (b"\x80\x01",),
}
ISO_MEDIA = {".mp4", ".m4a", ".mov", ".avif", ".heic"}
# Non hanno una firma da controllare: si elencano a parte.
SENZA_FIRMA = {".br"}
TESTO = {".js", ".cjs", ".mjs", ".json", ".html", ".css", ".ts", ".txt", ".yaml", ".yml"}
INDIRIZZO = re.compile(rb"(?:https?|wss?)://([A-Za-z0-9][A-Za-z0-9.-]{2,80}\.[A-Za-z]{2,12})(?![A-Za-z0-9-])")


def entropia(dati: bytes) -> float:
    if not dati:
        return 0.0
    n = len(dati)
    return -sum(c / n * math.log2(c / n) for c in Counter(dati).values())


def illeggibile(nome: str, dati: bytes) -> bool:
    """Contenuto che sembra casuale e non si spiega con il suo formato."""
    if len(dati) < 4096:
        return False
    est = os.path.splitext(nome)[1].lower()
    if est in SENZA_FIRMA:
        return False
    if est in FIRME and dati.startswith(FIRME[est]):
        return False
    if est in ISO_MEDIA and dati[4:8] == b"ftyp":
        return False
    campione = dati[:16384] if len(dati) < 32768 else dati[:16384] + dati[-16384:]
    # Filtro rapido: ciò che si comprime non è casuale.
    if len(zlib.compress(campione, 1)) < len(campione) * 0.98:
        return False
    # Un campione piccolo di dati casuali non arriva a 8: la soglia lo segue.
    soglia = 7.95 if len(campione) >= 16384 else 7.9 if len(campione) >= 8192 else 7.8
    return entropia(campione) >= soglia


def conserva(deposito: Path, sha: str, dati: bytes) -> None:
    """Il contenuto resta anche quando l'aggiornamento cancella la versione di prima."""
    destinazione = deposito / sha[:2] / f"{sha}.gz"
    if not destinazione.exists():
        destinazione.parent.mkdir(parents=True, exist_ok=True)
        destinazione.write_bytes(gzip.compress(dati, 1))


def scheda(nome: str, dati: bytes, indirizzi: set, deposito=None) -> dict:
    voce = {"byte": len(dati), "sha256": hashlib.sha256(dati).hexdigest()}
    if illeggibile(nome, dati):
        voce["illeggibile"] = True
    est = os.path.splitext(nome)[1].lower()
    if est in TESTO:
        indirizzi.update(m.decode("ascii").lower() for m in INDIRIZZO.findall(dati))
    if deposito and (est in CODICE or voce.get("illeggibile")) and len(dati) <= MASSIMO_CONSERVATO:
        conserva(deposito, voce["sha256"], dati)
    return voce


def leggi_asar(percorso: Path):
    """Restituisce (nome, byte) per ogni file dentro un archivio asar."""
    with percorso.open("rb") as f:
        testa = f.read(16)
        _, lung_blocco, _, lung_json = struct.unpack("<4I", testa)
        albero = json.loads(f.read(lung_json))
        base = 8 + lung_blocco

        def visita(nodo, prefisso):
            for nome, figlio in nodo.get("files", {}).items():
                interno = f"{prefisso}{nome}"
                if "files" in figlio:
                    yield from visita(figlio, interno + "/")
                elif "offset" in figlio:
                    f.seek(base + int(figlio["offset"]))
                    yield interno, f.read(int(figlio["size"]))

        yield from visita(albero, "")


def fotografa(radice: Path, deposito=None) -> dict:
    file, indirizzi, mancati = {}, set(), []
    for cartella, _, nomi in os.walk(radice, onerror=lambda e: mancati.append(str(e.filename))):
        for nome in nomi:
            p = Path(cartella) / nome
            rel = p.relative_to(radice).as_posix()
            try:
                if nome.endswith(".asar"):
                    for interno, dati in leggi_asar(p):
                        file[f"{rel}!/{interno}"] = scheda(interno, dati, indirizzi, deposito)
                else:
                    file[rel] = scheda(nome, p.read_bytes(), indirizzi, deposito)
            except (OSError, ValueError, struct.error) as errore:
                mancati.append(f"{rel}: {type(errore).__name__}")
    return {"file": file, "indirizzi": sorted(indirizzi), "non_letti": mancati}


def scopri_app() -> dict:
    trovate = {}
    if os.name == "nt":
        comando = ("Get-AppxPackage | Where-Object { $_.Name -match '%s' } | "
                   "ForEach-Object { '{0}|{1}|{2}' -f $_.Name,$_.Version,$_.InstallLocation }"
                   % "|".join(NOMI_APPX))
        try:
            uscita = subprocess.run(["powershell", "-NoProfile", "-Command", comando],
                                    capture_output=True, text=True, timeout=60).stdout
        except (OSError, subprocess.TimeoutExpired):
            uscita = ""
        for riga in uscita.splitlines():
            parti = riga.strip().split("|")
            if len(parti) == 3 and parti[2] and Path(parti[2]).is_dir():
                trovate[nome_stabile(parti[0])] = (parti[1], Path(parti[2]))
        locale = Path(os.environ.get("LOCALAPPDATA", ""))
        for rel in PROGRAMMI:
            p = locale / rel
            if locale.is_absolute() and p.is_dir():
                trovate[p.name] = ("", p)
    elif sys.platform == "darwin":
        for base in (Path("/Applications"), Path.home() / "Applications"):
            for nome in APP_MAC:
                p = base / f"{nome}.app"
                if p.is_dir():
                    trovate[nome] = ("", p)
    for nome, percorso in SCARICATO:
        p = Path(os.path.expandvars(os.path.expanduser(percorso)))
        if p.is_dir():
            trovate[nome] = ("", p)
    return trovate


def nome_stabile(nome: str) -> str:
    """Alcuni pacchetti portano la versione nel nome: l'app resta la stessa."""
    return re.sub(r"\.v\d+(?:-\d+)+$", "", nome)


def differenze(prima: dict, dopo: dict) -> dict:
    a, b = prima["file"], dopo["file"]
    nuovi = sorted(set(b) - set(a))
    tolti = sorted(set(a) - set(b))
    cambiati = sorted(k for k in set(a) & set(b) if a[k]["sha256"] != b[k]["sha256"])
    # Un archivio o un file rinominato cambia percorso: conta il contenuto.
    gia_visti = {v["sha256"] for v in a.values()}
    opachi = [k for k in nuovi + cambiati
              if b[k].get("illeggibile") and b[k]["sha256"] not in gia_visti]
    return {"nuovi": nuovi, "tolti": tolti, "cambiati": cambiati, "illeggibili_nuovi": opachi,
            "indirizzi_nuovi": sorted(set(dopo["indirizzi"]) - set(prima["indirizzi"]))}


def stampa_elenco(titolo, voci, testi, foto=None, massimo=25):
    if not voci:
        return
    print(f"  {titolo}: {len(voci)}")
    for v in voci[:massimo]:
        peso = f" ({foto['file'][v]['byte']:,} {testi['byte']})" if foto and v in foto["file"] else ""
        print(f"    {v}{peso}")
    if len(voci) > massimo:
        print("    " + testi["altri"].format(n=len(voci) - massimo))


def esegui(argv=None) -> int:
    """Come main, raccogliendo ciò che viene detto per il rapporto e l'avviso."""
    grezzi = list(sys.argv[1:] if argv is None else argv)
    ap = argparse.ArgumentParser(add_help=False)
    ap.add_argument("--rapporto")
    ap.add_argument("--avviso")
    scelte, _ = ap.parse_known_args(grezzi)
    if not (scelte.rapporto or scelte.avviso):
        return main(grezzi)
    schermo, detto = sys.stdout, io.StringIO()
    with contextlib.redirect_stdout(detto), contextlib.redirect_stderr(detto):
        try:
            codice = main(grezzi)
        except Exception:
            traceback.print_exc()
            codice = 3
    testo = detto.getvalue()
    if schermo:
        schermo.write(testo)
    cambiato = any(x in testo for x in ("file nuovi", "files added", "versione:", "version:"))
    ora = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    if scelte.rapporto and (cambiato or codice):
        cartella = Path(scelte.rapporto)
        cartella.mkdir(parents=True, exist_ok=True)
        (cartella / f"{ora}.txt").write_text(testo, encoding="utf-8")
    if scelte.avviso and codice:
        Path(scelte.avviso).write_text(testo, encoding="utf-8")
    return codice


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dove", default=str(Path.home() / ".sorveglianza-ai"),
                    help="cartella delle fotografie / pictures folder")
    ap.add_argument("--lang", choices=("it", "en"), default="it")
    ap.add_argument("--conserva", metavar="CARTELLA",
                    help="tiene copia di codice e file illeggibili di ogni versione / keep a copy of code and unreadable files")
    ap.add_argument("--rapporto", metavar="CARTELLA", help="scrive un rapporto quando qualcosa cambia / write a report on change")
    ap.add_argument("--avviso", metavar="FILE", help="scrive questo file solo se c'e' qualcosa da guardare / alert file")
    ap.add_argument("--app", action="append", default=[], metavar="NOME=CARTELLA")
    ap.add_argument("--solo-indicate", action="store_true", help="non cercare le app installate")
    args = ap.parse_args(argv)
    for flusso in (sys.stdout, sys.stderr):
        if hasattr(flusso, "reconfigure"):
            flusso.reconfigure(encoding="utf-8", errors="replace")

    testi = TESTI[args.lang]
    deposito = Path(args.conserva) if args.conserva else None
    app = {} if args.solo_indicate else scopri_app()
    for voce in args.app:
        nome, _, cartella = voce.partition("=")
        if not cartella or not Path(cartella).is_dir():
            ap.error(f"--app vuole NOME=CARTELLA esistente: {voce}")
        app[nome] = ("", Path(cartella))
    if not app:
        print(testi["nessuna_app"])
        return 2

    dove = Path(args.dove)
    da_guardare = False
    for nome, (versione, radice) in sorted(app.items()):
        cartella = dove / re.sub(r"[^A-Za-z0-9._-]", "_", nome)
        cartella.mkdir(parents=True, exist_ok=True)
        precedenti = sorted(cartella.glob("*.json"))
        foto = fotografa(radice, deposito)
        foto.update(app=nome, versione=versione, radice=str(radice),
                    quando=dt.datetime.now().astimezone().isoformat(timespec="seconds"))
        prima = json.loads(precedenti[-1].read_text(encoding="utf-8")) if precedenti else None
        d = differenze(prima, foto) if prima else None
        if (d is None or any(d.values()) or prima.get("versione") != versione
                or prima.get("non_letti", []) != foto["non_letti"]):
            marca = dt.datetime.now().strftime("%Y%m%dT%H%M%S%f")
            (cartella / f"{marca}.json").write_text(json.dumps(foto, ensure_ascii=False), encoding="utf-8")

        print(f"\n== {nome} {versione}".rstrip() + f"  [{len(foto['file'])} file]")
        stampa_elenco(testi["non_letti"], foto["non_letti"], testi, massimo=5)
        if not precedenti:
            opachi = sorted(k for k, v in foto["file"].items() if v.get("illeggibile"))
            print("  " + testi["prima"])
            stampa_elenco(testi["gia"], opachi, testi, foto, massimo=10)
            continue
        if prima.get("versione") != versione:
            print(f"  {testi['versione']}: {prima.get('versione') or '?'} -> {versione or '?'}")
        persi = sorted(set(foto["non_letti"]) - set(prima.get("non_letti", [])))
        if not any(d.values()) and not persi:
            print("  " + (testi["uguale_letti"].format(n=len(foto["non_letti"])) if foto["non_letti"] else testi["uguale"]))
            continue
        print("  " + testi["conta"].format(n=len(d["nuovi"]), t=len(d["tolti"]), c=len(d["cambiati"])))
        stampa_elenco(testi["guarda"], d["illeggibili_nuovi"], testi, foto)
        stampa_elenco(testi["indirizzi_g"], d["indirizzi_nuovi"], testi)
        stampa_elenco(testi["illeggibili_n"], persi, testi)
        codice = [k for k in d["cambiati"] if os.path.splitext(k)[1].lower() in CODICE]
        stampa_elenco(testi["codice"], codice, testi, foto, massimo=25)
        stampa_elenco(testi["nuovi"], d["nuovi"], testi, foto, massimo=15)
        da_guardare = da_guardare or bool(d["illeggibili_nuovi"] or d["indirizzi_nuovi"] or persi)
    # Solo le proprie fotografie: nella stessa cartella può vivere altro (custodia).
    viste = {p.parent.name for p in dove.glob("*/*.json") if re.fullmatch(r"\d{8}T\d+", p.stem)}
    sparite = sorted(viste - {re.sub(r"[^A-Za-z0-9._-]", "_", n) for n in app})
    if sparite:
        print()
        stampa_elenco(testi["sparite"], sparite, testi)
        da_guardare = True
    print("\n" + testi["salvate"].format(d=dove))
    return 1 if da_guardare else 0


if __name__ == "__main__":
    sys.exit(esegui())
