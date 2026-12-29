"""Prove su app finte: un aggiornamento aggiunge un blocco cifrato dentro app.asar."""
import contextlib
import io
import json
import os
import struct
import tempfile
import unittest
from pathlib import Path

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

    def test_finta_immagine(self):
        self.assertTrue(sorveglia.illeggibile("foto.png", os.urandom(20000)))
        self.assertFalse(sorveglia.illeggibile("foto.png", self.immagine))
        self.assertFalse(sorveglia.illeggibile("main.js", self.codice))

    def test_limite_dichiarato_la_firma_copiata_passa(self):
        """Chi mette la firma di un PNG davanti a dati cifrati non viene visto."""
        self.assertFalse(sorveglia.illeggibile("x.png", b"\x89PNG" + os.urandom(20000)))


if __name__ == "__main__":
    unittest.main()
