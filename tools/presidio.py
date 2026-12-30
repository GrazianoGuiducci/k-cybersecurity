"""K-Cybersecurity 0.2.8 — presidio locale / local watch. See LICENSE."""
import argparse
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time

import custodia
import sorveglia


def defender():
    if os.name != "nt":
        return "n/a"
    exe = Path(os.environ["SystemRoot"]) / "System32/WindowsPowerShell/v1.0/powershell.exe"
    script = """
$ErrorActionPreference='Stop'
$s=Get-CimInstance -Namespace root/Microsoft/Windows/Defender -ClassName MSFT_MpComputerStatus
$n=@(Get-CimInstance -Namespace root/Microsoft/Windows/Defender -ClassName MSFT_MpThreat | Where-Object IsActive).Count
if ($n) {'active_detection'} elseif (!$s.RealTimeProtectionEnabled -or !$s.AntivirusEnabled) {'check_protection'}
elseif ($s.DefenderSignaturesOutOfDate) {'check_signatures'} else {'on'}
"""
    try:
        r = subprocess.run([exe, "-NoProfile", "-NonInteractive", "-Command", script],
                           timeout=40, capture_output=True, check=True)
        state = r.stdout.decode("ascii").strip()
        return state if state in {"on", "check_signatures", "active_detection", "check_protection"} else "unknown"
    except (OSError, ValueError, subprocess.SubprocessError):
        return "unknown"


def compare(seal, data, missing, previous):
    # A missing entry and a missing observation are different facts.
    current = {name: hashlib.sha256(raw).hexdigest() for name, raw in data.items()}
    changes = {name: current.get(name) for name in sorted(current.keys() | seal.keys())
               if name not in missing and seal.get(name) != current.get(name)}
    fresh = [k for k in changes if k not in previous or previous[k] != changes[k]]
    hints = [k for k, raw in data.items() if len(raw) < 2_000_000 and custodia.CHIAVE.search(raw)]
    return changes, fresh, sorted(hints)


def check(folder, code, lang, remember, apps):
    en = lang == "en"
    raw = (folder / "sigillo.json").read_bytes()
    code = code.lower()
    if custodia.codice(raw.decode("utf-8")) != code:
        raise ValueError("Seal mismatch" if en else "Codice del sigillo diverso")
    seal = json.loads(raw)
    status = folder / "presidio.json"
    old = json.loads(status.read_bytes()) if status.exists() else {}
    if old.get("seal") != code:
        old = {}
    files, missed = custodia.raccogli(seal["progetti"])
    if not files and not missed and not seal["file"]:
        raise ValueError("Empty inventory" if en else "Nessun file letto")
    if missed:
        print("Incomplete, unreadable entries:" if en else "Incompleto, voci non lette:", len(missed))
    changes, fresh, hints = compare(seal["file"], files, missed, old.get("review", {}))
    if remember and any(item is None for item in changes.values()):
        print("Review blocked: missing file or changed scope" if en else "Verifica sospesa: file assente o campo diverso")
        return 2
    if remember and missed:
        return 2
    if remember and (old.get("changes") != changes or old.get("unreadable")):
        print("Run a fresh check before recording" if en else "Ripetere il controllo prima di annotare")
        return 2
    if remember:
        old["review"] = changes
        fresh = []
    health = defender()
    print("Defender", health)
    print("Seal differences:" if en else "Differenze dal sigillo:", len(changes))
    print("Outside review:" if en else "Fuori verifica:", len(fresh))
    for k in fresh:
        print("!", repr(k))
    print("Possible secrets:" if en else "Possibili credenziali:", len(hints))
    for k in hints:
        print("?", repr(k))
    now = int(time.time())
    urgent = bool(fresh or hints or missed or health not in ("on", "n/a"))
    # Re-check the app inventory sooner for an hour after a signal.
    until = max(old.get("until", 0), now + 3600 if urgent else 0)
    last = old.get("apps_at", 0)
    result = old.get("apps_result")
    if apps and (not last or now - last >= (900 if now < until else 43200)):
        result = sorveglia.main(["--lang", lang])
        last = now
        if result:
            until = now + 3600
    report = dict(seal=code, checked=datetime.now().astimezone().isoformat(timespec="seconds"),
                  changes=changes, review=old.get("review", {}), outside_review=fresh,
                  possible_secrets=hints, unreadable=missed, defender=health,
                  until=until, apps_at=last, apps_result=result)
    tmp = status.with_suffix(".tmp")
    tmp.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(status)
    print(status)
    if missed or health == "unknown" or (apps and result not in (0, 1)):
        return 2
    return int(bool(changes or urgent or (apps and result)))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--code", "--codice", required=True, help="codice del sigillo / seal code")
    ap.add_argument("--lang", choices=["it", "en"], default="it")
    ap.add_argument("--apps", action="store_true", help="includi sorveglia / include app snapshots")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--watch", action="store_true", help="ogni 5 minuti / every 5 minutes")
    mode.add_argument("--remember", action="store_true", help="annota le differenze viste / record reviewed differences")
    args = ap.parse_args(argv)
    folder = Path.home() / ".sorveglianza-ai" / "custodia"
    while True:
        try:
            code = check(folder, args.code, args.lang, args.remember, args.apps)
        except (OSError, ValueError, TypeError, KeyError, AttributeError) as error:
            print("Check incomplete" if args.lang == "en" else "Controllo incompleto", type(error).__name__)
            return 2
        if not args.watch:
            return code
        print("Ctrl+C to stop" if args.lang == "en" else "Ctrl+C per fermare", flush=True)
        time.sleep(300)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        sys.exit(0)
