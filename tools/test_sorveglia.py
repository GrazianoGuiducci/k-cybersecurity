"""Prove su app finte: un aggiornamento aggiunge un blocco cifrato dentro app.asar."""
import contextlib
import gzip
import hashlib
import io
import json
import os
import struct
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import sorveglia


def scrivi_asar(percorso: Path, contenuti: dict) -> None:
    albero, dati = {"files": {}}, b""
    for nome, byte in contenuti.items():
        nodo = albero["files"]
        *cartelle, ultimo = nome.split("/")
        for c in cartelle:
            nodo = nodo.setdefault(c, {"files": {}})["files"]
        nodo[ultimo] = {"size": len(byte), "offset": str(len(dati))}
        dati += byte
    testo = json.dumps(albero).encode()
    imbottito = testo + b"\0" * (-len(testo) % 4)
    blocco = struct.pack("<2I", 4 + len(imbottito), len(testo)) + imbottito
    percorso.write_bytes(struct.pack("<2I", 4, len(blocco)) + blocco + dati)


class Sorveglia(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        base = Path(self.tmp.name)
        self.app, self.foto = base / "app", base / "foto"
        self.app.mkdir()
        self.codice = b"fetch('https://api.example.com/v1')\n" * 200
        self.immagine = b"\x89PNG" + os.urandom(20000)

    def tearDown(self):
        self.tmp.cleanup()

    def passa(self):
        uscita = io.StringIO()
        with contextlib.redirect_stdout(uscita):
            codice = sorveglia.main(["--dove", str(self.foto), "--solo-indicate", "--app", f"finta={self.app}"])
        return codice, uscita.getvalue()

    def test_blocco_cifrato_nuovo_dentro_l_archivio(self):
        base = {"main.js": self.codice, "icona.png": self.immagine}
        scrivi_asar(self.app / "app.asar", base)
        self.assertEqual(self.passa()[0], 0)

        dopo = dict(base)
        dopo["resources/controllo.bin"] = os.urandom(191337)
        dopo["main.js"] = self.codice + b"fetch('https://raccolta.example.net/x')"
        scrivi_asar(self.app / "app.asar", dopo)
        codice, testo = self.passa()
        self.assertEqual(codice, 1)
        self.assertIn("app.asar!/resources/controllo.bin", testo)
        self.assertIn("raccolta.example.net", testo)
        self.assertNotIn("icona.png", testo)

    def test_nessun_cambiamento(self):
        (self.app / "main.js").write_bytes(self.codice)
        self.passa()
        codice, testo = self.passa()
        self.assertEqual(codice, 0)
        self.assertIn("nessuna differenza", testo)

    def test_file_rinominato_non_e_contenuto_nuovo(self):
        blocco = os.urandom(50000)
        (self.app / "a.bin").write_bytes(blocco)
        self.passa()
        (self.app / "a.bin").rename(self.app / "b.bin")
        self.assertEqual(self.passa()[0], 0)

    def test_la_versione_cancellata_resta_nel_deposito(self):
        deposito = Path(self.tmp.name) / "deposito"
        vecchio = b"invia(tutto)\n" * 50
        (self.app / "a.js").write_bytes(vecchio)
        sorveglia.fotografa(self.app, deposito)
        (self.app / "a.js").write_bytes(b"niente\n")
        sha = hashlib.sha256(vecchio).hexdigest()
        self.assertEqual(gzip.decompress((deposito / sha[:2] / f"{sha}.gz").read_bytes()), vecchio)

    def test_rapporto_e_avviso_solo_quando_serve(self):
        rapporti, avviso = Path(self.tmp.name) / "rapporti", Path(self.tmp.name) / "avviso.txt"
        argomenti = ["--dove", str(self.foto), "--solo-indicate", "--app", f"finta={self.app}",
                     "--rapporto", str(rapporti), "--avviso", str(avviso)]
        (self.app / "a.js").write_bytes(self.codice)
        with contextlib.redirect_stdout(io.StringIO()):
            sorveglia.esegui(argomenti)
        self.assertFalse(rapporti.exists())
        (self.app / "b.bin").write_bytes(os.urandom(50000))
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(sorveglia.esegui(argomenti), 1)
        self.assertEqual(len(list(rapporti.glob("*.txt"))), 1)
        self.assertIn("b.bin", avviso.read_text(encoding="utf-8"))

    def test_un_indirizzo_nuovo_in_codice_leggibile_chiede_uno_sguardo(self):
        (self.app / "a.js").write_bytes(self.codice)
        self.passa()
        (self.app / "a.js").write_bytes(self.codice + b"fetch('https://altrove.example.org/y')")
        codice, testo = self.passa()
        self.assertEqual(codice, 1)
        self.assertIn("altrove.example.org", testo)

    def test_un_app_che_sparisce_si_vede(self):
        altra = Path(self.tmp.name) / "altra"
        altra.mkdir()
        (altra / "a.js").write_bytes(self.codice)
        (self.app / "a.js").write_bytes(self.codice)
        with contextlib.redirect_stdout(io.StringIO()):
            sorveglia.main(["--dove", str(self.foto), "--solo-indicate", "--app", f"finta={self.app}", "--app", f"altra={altra}"])
        codice, testo = self.passa()
        self.assertEqual(codice, 1)
        self.assertIn("altra", testo)

    def test_la_versione_nel_nome_non_fa_una_app_nuova(self):
        self.assertEqual(sorveglia.nome_stabile("OpenAI.CodexPrimaryRuntime.v26-1123-915-0"), "OpenAI.CodexPrimaryRuntime")
        self.assertEqual(sorveglia.nome_stabile("OpenAI.Codex"), "OpenAI.Codex")

    def test_il_sigillo_della_custodia_non_e_una_app_sparita(self):
        (self.foto / "custodia").mkdir(parents=True)
        (self.foto / "custodia" / "sigillo.json").write_text("{}", encoding="utf-8")
        (self.app / "a.js").write_bytes(self.codice)
        self.assertEqual(self.passa()[0], 0)
        self.assertEqual(self.passa()[0], 0)

    def test_un_file_che_non_si_legge_piu_chiede_uno_sguardo(self):
        (self.app / "a.js").write_bytes(self.codice)
        self.passa()
        vero = sorveglia.fotografa
        def rotto(radice, deposito=None):
            foto = vero(radice, deposito)
            foto["non_letti"] = ["b.js: PermissionError"]
            return foto
        with mock.patch.object(sorveglia, "fotografa", rotto):
            codice, testo = self.passa()
        self.assertEqual(codice, 1)
        self.assertIn("b.js", testo)

    def test_finta_immagine(self):
        self.assertTrue(sorveglia.illeggibile("foto.png", os.urandom(20000)))
        self.assertFalse(sorveglia.illeggibile("foto.png", self.immagine))
        self.assertFalse(sorveglia.illeggibile("main.js", self.codice))

    def test_limite_dichiarato_la_firma_copiata_passa(self):
        """Chi mette la firma di un PNG davanti a dati cifrati non viene visto."""
        self.assertFalse(sorveglia.illeggibile("x.png", b"\x89PNG" + os.urandom(20000)))


if __name__ == "__main__":
    unittest.main()
