#!/usr/bin/env python3
"""Che cosa è cambiato in ciò che guida le AI di questo computer.
What changed in the files that steer the AIs on this computer.

K-Cybersecurity - https://github.com/GrazianoGuiducci/k-cybersecurity
Termini d'uso / terms of use: file LICENSE.

    python custodia.py --sigilla                 accetta lo stato presente / accept the present state
    python custodia.py                           che cosa è cambiato / what changed
    python custodia.py --codice 1a2b-...         confronta anche il codice annotato / check the code you noted
    python custodia.py --progetto CARTELLA ...   guarda anche un progetto (insieme a --sigilla) / also watch a project
    --lang en                                    English

Guarda istruzioni, memorie, competenze, programmi automatici (hook) e
collegamenti di Claude, Codex, Gemini, Cursor e Copilot. Legge soltanto quei
file e non invia nulla in rete. Il codice del sigillo si annota fuori dal
computer: chi riscrivesse file e sigillo insieme otterrebbe un codice diverso.

It watches instructions, memories, skills, automatic programs (hooks) and
connections. It only reads those files and sends nothing over the network. Keep
the seal code outside the computer: rewriting files and seal together yields a
different code.
"""
import argparse
import difflib
import hashlib
import json
import os
import re
import shutil
import sys
from pathlib import Path

# "percorso#chiave": di quel file si guarda solo quella parte, perché l'app
# riscrive il resto (preferenze, finestre) di continuo.
CASA = (
    "~/.claude/CLAUDE.md", "~/.claude/settings.json", "~/.claude/skills", "~/.claude/agents",
    "~/.claude/commands", "~/.claude/hooks", "~/.claude/projects/*/memory", "~/.claude.json#mcpServers",
    "$APPDATA/Claude/claude_desktop_config.json#mcpServers",
    "~/Library/Application Support/Claude/claude_desktop_config.json#mcpServers",
    "~/.codex/AGENTS.md", "~/.codex/config.toml", "~/.codex/hooks.json", "~/.codex/skills", "~/.codex/prompts",
    "~/.agents/skills", "~/.gemini/GEMINI.md", "~/.gemini/settings.json", "~/.gemini/extensions",
    "~/.cursor/mcp.json", "~/.cursor/hooks.json", "~/.cursor/rules",
)
PROGETTO = (
    "CLAUDE.md", "CLAUDE.local.md", "AGENTS.md", "GEMINI.md", ".mcp.json", ".cursorrules",
    ".claude/settings.json", ".claude/settings.local.json", ".claude/launch.json", ".claude/skills",
    ".claude/agents", ".claude/commands", ".claude/hooks", ".codex/config.toml", ".codex/skills",
    ".cursor/rules", ".cursor/mcp.json", ".cursor/hooks.json", ".gemini/settings.json",
    ".github/copilot-instructions.md", ".github/instructions", ".vscode/mcp.json",
)
CON_COPIA = {".md", ".mdc", ".py", ".sh", ".ps1", ".js", ".mjs", ".cjs", ".ts", ".txt", ".yaml", ".yml"}
SALTA = {"__pycache__", ".git", "node_modules"}
# Somiglia a una chiave scritta in chiaro: si dice il nome del file, mai il contenuto.
CHIAVE = re.compile(
    rb"""(?:TOKEN|API_?KEY|SECRET|PASSWORD|PASSWD)\w*["']?\s*[=:]\s*["']?(?=[A-Za-z_\-./+]*\d)[A-Za-z0-9_\-./+]{12,}"""
    rb"""|\s-pw\s+\S{6,}|sshpass\s+-p\s*\S{6,}|\bsk-[A-Za-z0-9_\-]{16,}|\bgh[opsu]_[A-Za-z0-9]{20,}"""
    rb"""|PASSW\w*[ "'`*]*[=:][ "'`*]*[^\s"'`*]{6,}["'`*]*\s*$|BEGIN [A-Z ]*PRIVATE KEY""", re.I | re.M)

TESTI = {
    "it": {
        "niente": "Non trovo file che guidano un'AI. Indica un progetto con --progetto CARTELLA --sigilla.",
        "senza": "Nessun sigillo. Guarda l'elenco qui sotto; se è tutto tuo, ripeti con --sigilla.",
        "sigillato": "Sigillati {n} file.",
        "codice": "Codice del sigillo: {c}",
        "annota": "Annotalo FUORI da questo computer (un foglio, il telefono).",
        "confronta": "È quello che hai annotato? Se è diverso, ricontrolla di averlo copiato bene: poi, qualcuno ha rifatto il sigillo.",
        "diverso": "ESITO INDETERMINATO: il sigillo su questo computer NON è quello che hai annotato.",
        "uguale": "Il codice corrisponde a quello annotato.",
        "come": "Tutto come al sigillo ({n} file).", "come_letti": "Nessuna differenza nei {n} file letti.",
        "mancati": "ESITO INCOMPLETO, non si riesce a leggere: {n}",
        "rovinata": "(righe non mostrate: la copia per il confronto è stata cambiata)",
        "CAMBIATI": "CAMBIATI", "COMPARSI": "COMPARSI", "SPARITI": "SPARITI",
        "altre": "… e altre {n} righe", "altri": "… e altri {n}",
        "coperto": "(righe non mostrate: il file sembra contenere una chiave)",
        "chiavi": "FILE CHE SEMBRANO CONTENERE UNA CHIAVE O UNA PASSWORD IN CHIARO: {n}",
        "chiavi2": "Conviene toglierla e cambiarla, soprattutto prima di far leggere il file a un'altra AI.",
        "dopo": "Se riconosci ogni cambiamento, accettalo con --sigilla. Se no, chiedi chi l'ha fatto.",
    },
    "en": {
        "niente": "No files steering an AI were found. Point to a project with --progetto FOLDER --sigilla.",
        "senza": "No seal yet. Look at the list below; if it is all yours, repeat with --sigilla.",
        "sigillato": "Sealed {n} files.",
        "codice": "Seal code: {c}",
        "annota": "Write it down OUTSIDE this computer (paper, phone).",
        "confronta": "Is it the one you wrote down? If not, check you copied it well: then, someone made the seal again.",
        "diverso": "UNDETERMINED: the seal on this computer is NOT the one you wrote down.",
        "uguale": "The code matches the one you wrote down.",
        "come": "Everything matches the seal ({n} files).", "come_letti": "No difference in the {n} files read.",
        "mancati": "INCOMPLETE, could not read: {n}",
        "rovinata": "(lines not shown: the copy used to compare was changed)",
        "CAMBIATI": "CHANGED", "COMPARSI": "APPEARED", "SPARITI": "GONE",
        "altre": "… and {n} more lines", "altri": "… and {n} more",
        "coperto": "(lines not shown: the file seems to contain a key)",
        "chiavi": "FILES THAT SEEM TO CONTAIN A KEY OR PASSWORD IN CLEAR TEXT: {n}",
        "chiavi2": "Better remove and change it, above all before another AI reads the file.",
        "dopo": "If you recognise every change, accept it with --sigilla. If not, ask who made it.",
    },
}


def apri(percorso: str) -> Path:
    return Path(os.path.expandvars(os.path.expanduser(percorso)))


def voci(progetti) -> list:
    """(percorso, chiave) dei file e delle cartelle da guardare, se esistono."""
    # Il percorso di un progetto si usa com'è: può contenere # o $.
    trovate = [(Path(p) / m, "") for p in progetti for m in PROGETTO if (Path(p) / m).exists()]
    for modello in CASA:
        percorso, _, chiave = modello.partition("#")
        p = apri(percorso)
        if "$" in str(p):
            continue
        if "*" in percorso:
            radice, resto = percorso.split("*", 1)
            base = apri(radice)
            candidati = sorted(base.glob("*" + resto)) if base.is_dir() else []
        else:
            candidati = [p] if p.exists() else []
        trovate += [(c, chiave) for c in candidati]
    return trovate


def leggi(p: Path, chiave: str) -> bytes:
    dati = p.read_bytes()
    if not chiave:
        return dati
    try:
        parte = json.loads(dati.decode("utf-8-sig")).get(chiave, {})
    except (ValueError, AttributeError):
        return dati
    return json.dumps(parte, sort_keys=True, ensure_ascii=False).encode("utf-8")


def nome_breve(p: Path) -> str:
    try:
        return "~/" + p.resolve().relative_to(Path.home().resolve()).as_posix()
    except ValueError:
        return p.resolve().as_posix()


def raccogli(progetti) -> tuple:
    """({nome: contenuto guardato}, nomi che non si riescono a leggere)."""
    trovati, mancati = {}, []
    mancati += [p for p in progetti if not Path(p).is_dir()]
    for radice, chiave in voci(progetti):
        if radice.is_file():
            file = [radice]
        else:
            file = []
            for cartella, sotto, nomi in os.walk(radice, onerror=lambda e: mancati.append(nome_breve(Path(e.filename)))):
                sotto[:] = [s for s in sotto if s not in SALTA]
                file += [Path(cartella) / n for n in nomi]
        for p in file:
            nome = nome_breve(p) + (f"#{chiave}" if chiave else "")
            try:
                trovati[nome] = leggi(p, chiave)
            except OSError:
                mancati.append(nome)
    return trovati, sorted(set(mancati))


def codice(testo: str) -> str:
    impronta = hashlib.sha256(testo.encode("utf-8")).hexdigest()[:16]
    return "-".join(impronta[i:i + 4] for i in range(0, 16, 4))


def copia_di(cartella: Path, nome: str) -> Path:
    return cartella / "copie" / hashlib.sha256(nome.encode("utf-8")).hexdigest()


def righe_cambiate(prima: bytes, dopo: bytes, testi: dict, massimo: int = 10) -> list:
    a, b = (x.decode("utf-8", "replace").splitlines() for x in (prima, dopo))
    righe = [r[:160] for r in difflib.unified_diff(a, b, lineterm="", n=0)
             if r[:1] in "+-" and not r.startswith(("+++", "---"))]
    return righe[:massimo] + ([testi["altre"].format(n=len(righe) - massimo)] if len(righe) > massimo else [])


def segnala_mancati(mancati: list, testi: dict) -> None:
    if mancati:
        print("\n" + testi["mancati"].format(n=len(mancati)))
        for n in mancati[:30]:
            print(f"  {n}")
        if len(mancati) > 30:
            print("  " + testi["altri"].format(n=len(mancati) - 30))


def segnala_chiavi(ora: dict, testi: dict) -> None:
    con_chiave = sorted(n for n, d in ora.items() if len(d) < 2_000_000 and CHIAVE.search(d))
    if con_chiave:
        print("\n" + testi["chiavi"].format(n=len(con_chiave)))
        for n in con_chiave[:30]:
            print(f"  {n}")
        if len(con_chiave) > 30:
            print("  " + testi["altri"].format(n=len(con_chiave) - 30))
        print(testi["chiavi2"])


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sigilla", "--seal", action="store_true")
    ap.add_argument("--codice", "--code", metavar="XXXX-XXXX-XXXX-XXXX")
    ap.add_argument("--progetto", "--project", action="append", default=[], metavar="CARTELLA")
    ap.add_argument("--senza-righe", "--no-lines", action="store_true", dest="senza_righe",
                    help="con --sigilla: nessuna copia dei testi, si vedono solo i nomi / no text copies, names only")
    ap.add_argument("--dove", default=str(Path.home() / ".sorveglianza-ai" / "custodia"))
    ap.add_argument("--lang", choices=("it", "en"), default="it")
    args = ap.parse_args(argv)
    for flusso in (sys.stdout, sys.stderr):
        if hasattr(flusso, "reconfigure"):
            flusso.reconfigure(encoding="utf-8", errors="replace")
    testi, dove = TESTI[args.lang], Path(args.dove)
    for p in args.progetto:
        if not Path(p).is_dir():
            ap.error(f"--progetto: {p}")

    sigillo = dove / "sigillo.json"
    testo = sigillo.read_bytes().decode("utf-8") if sigillo.is_file() else ""
    prima = json.loads(testo) if testo else {"progetti": [], "file": {}}
    # I progetti scelti fanno parte del sigillo: toglierne uno cambia il codice.
    progetti = sorted(set(prima["progetti"]) | {Path(p).resolve().as_posix() for p in args.progetto})
    ora, mancati = raccogli(progetti)
    impronte = {n: hashlib.sha256(d).hexdigest() for n, d in ora.items()}
    if not ora and not mancati and not prima["file"]:
        print(testi["niente"])
        return 2

    if args.sigilla:
        nuovo = json.dumps({"progetti": progetti, "file": impronte}, sort_keys=True, indent=1, ensure_ascii=False)
        dove.mkdir(parents=True, exist_ok=True)
        sigillo.write_bytes(nuovo.encode("utf-8"))
        shutil.rmtree(dove / "copie", ignore_errors=True)
        if not args.senza_righe:
            (dove / "copie").mkdir(parents=True, exist_ok=True)
            for n, d in ora.items():
                if os.path.splitext(n)[1].lower() in CON_COPIA and not CHIAVE.search(d):
                    copia_di(dove, n).write_bytes(d)
        print(testi["sigillato"].format(n=len(ora)))
        segnala_chiavi(ora, testi)
        segnala_mancati(mancati, testi)
        print("\n" + testi["codice"].format(c=codice(nuovo)) + "\n" + testi["annota"])
        return 2 if mancati else 0

    if not testo:
        print(testi["senza"] + "\n")
        for n in sorted(ora)[:200]:
            print(f"  {n}")
        if len(ora) > 200:
            print("  " + testi["altri"].format(n=len(ora) - 200))
        segnala_chiavi(ora, testi)
        segnala_mancati(mancati, testi)
        return 2

    mio = codice(testo)
    print(testi["codice"].format(c=mio))
    incerto = False
    if args.codice:
        annotato = re.sub(r"[^0-9a-f]", "", args.codice.lower())
        incerto = annotato != mio.replace("-", "")
        print(testi["diverso"] if incerto else testi["uguale"])
    else:
        print(testi["confronta"])

    vecchie = prima["file"]
    gruppi = (("CAMBIATI", sorted(n for n in impronte.keys() & vecchie.keys() if impronte[n] != vecchie[n])),
              ("COMPARSI", sorted(impronte.keys() - vecchie.keys())),
              ("SPARITI", sorted(vecchie.keys() - impronte.keys() - set(mancati))))
    if not any(elenco for _, elenco in gruppi):
        print(testi["come_letti" if mancati else "come"].format(n=len(ora)))
        segnala_chiavi(ora, testi)
        segnala_mancati(mancati, testi)
        return 2 if incerto or mancati else 0
    for titolo, elenco in gruppi:
        if not elenco:
            continue
        print(f"\n{testi[titolo]}: {len(elenco)}")
        for n in elenco[:40]:
            print(f"  {n}")
            copia = copia_di(dove, n)
            if titolo == "CAMBIATI" and copia.is_file():
                # La versione nuova può contenere una chiave che prima non c'era.
                vecchia = copia.read_bytes()
                if CHIAVE.search(ora[n]):
                    righe = [testi["coperto"]]
                elif hashlib.sha256(vecchia).hexdigest() != vecchie[n]:
                    righe = [testi["rovinata"]]
                else:
                    righe = righe_cambiate(vecchia, ora[n], testi)
                for r in righe:
                    print(f"      {r}")
        if len(elenco) > 40:
            print("  " + testi["altri"].format(n=len(elenco) - 40))
    segnala_chiavi(ora, testi)
    segnala_mancati(mancati, testi)
    print("\n" + testi["dopo"])
    return 2 if incerto or mancati else 1


if __name__ == "__main__":
    sys.exit(main())
