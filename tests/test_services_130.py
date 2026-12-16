import hashlib
import json
import tempfile
import unittest
from pathlib import Path

import servicos_130 as services
from textos_130 import TEXTOS_130


def tr(key, **kwargs):
    text = TEXTOS_130["pt"].get(key, key)
    return text.format(**kwargs) if kwargs else text


class Services130Test(unittest.TestCase):
    def test_preflight_reports_errors_and_warnings(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            exe = root / "app.exe"
            exe.write_bytes(b"not a real installer")
            archive = root / "pack.zip"
            archive.write_bytes(b"not a real archive")
            jobs = [
                (0, {"name": "Sem origem", "source": str(root / "missing.exe"), "action": "Instalar"}),
                (1, {"name": "Sem destino", "source": str(archive), "action": "Extrair", "dest": ""}),
                (2, {"name": "EXE manual", "source": str(exe), "action": "Instalar", "args": ""}),
                (3, {"name": "Atalho sem portable", "source": str(archive), "action": "Extrair", "dest": str(root / "out"), "desktop": True}),
            ]
            errors, warnings = services.preflight_jobs(jobs, tr)
            self.assertTrue(any("arquivo de origem não encontrado" in item for item in errors))
            self.assertTrue(any("informe a pasta de destino" in item for item in errors))
            self.assertTrue(any("atalhos precisam" in item for item in errors))
            self.assertTrue(any("sem argumentos silenciosos" in item for item in warnings))
            self.assertTrue(all(isinstance(item, str) and item for item in errors + warnings))

    def test_simulation_shows_commands_and_hides_passwords(self):
        jobs = [
            (0, {"name": "MSI Teste", "source": r"C:\tmp\setup.msi", "action": "Instalar", "silent": True, "args": "/PROP=1"}),
            (1, {"name": "Pacote", "source": r"C:\tmp\pack.zip", "action": "Extrair", "dest": r"C:\tmp\out", "password": "segredo-visivel", "desktop": True, "startmenu": True, "portable": "app.exe"}),
            (2, {"name": "Instalador interno", "source": r"C:\tmp\pack.zip", "action": "Extrair e instalar", "dest": r"C:\tmp\out", "inner": r"setup.exe", "profile_name": "Perfil X"}),
        ]
        previews = services.simulate_jobs(jobs, tr, r"C:\tmp\logs")
        self.assertEqual(len(previews), 3)
        msi_text = "\n".join(previews[0]["lines"])
        self.assertIn("msiexec.exe /i", msi_text)
        self.assertIn("/quiet", msi_text)
        self.assertIn("/norestart", msi_text)
        self.assertIn("/PROP=1", msi_text)
        archive_text = "\n".join(previews[1]["lines"])
        self.assertIn("Extração:", archive_text)
        self.assertIn("senha configurada", archive_text)
        self.assertNotIn("segredo-visivel", archive_text)
        self.assertIn("Atalhos:", archive_text)
        self.assertIn("Perfil: Perfil X", "\n".join(previews[2]["lines"]))
        self.assertIn("MSI Teste", previews[0]["header"])

    def test_reports_include_summary_and_hashes(self):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "source.bin"
            source.write_bytes(b"conteudo de teste 1.3.0")
            expected = hashlib.sha256(source.read_bytes()).hexdigest()
            records = [
                {
                    "timestamp": "2026-12-16T18:00:00",
                    "run_id": "run-1",
                    "name": "Programa <Teste>",
                    "action": "Instalar",
                    "status": "success",
                    "duration": 1.25,
                    "exit_code": 0,
                    "source": str(source),
                    "message": "ok",
                    "logfile": str(Path(folder) / "run.log"),
                },
                {
                    "timestamp": "2026-12-16T18:00:03",
                    "run_id": "run-1",
                    "name": "Outro",
                    "action": "Extrair",
                    "status": "error",
                    "duration": 0.5,
                    "exit_code": 2,
                    "source": str(Path(folder) / "missing.zip"),
                    "message": "falhou",
                    "logfile": "",
                },
            ]
            as_json = json.loads(services.build_report(records, "json", tr, "1.3.0"))
            self.assertEqual(as_json["summary"], {"total": 2, "success": 1, "warning": 0, "error": 1})
            self.assertEqual(as_json["records"][0]["sha256"], expected)
            markdown = services.build_report(records, "md", tr, "1.3.0")
            self.assertIn("Programa <Teste>", markdown)
            self.assertIn(expected, markdown)
            self.assertIn("SHA-256 do arquivo", markdown)
            page = services.build_report(records, "html", tr, "1.3.0")
            self.assertIn("<table>", page)
            self.assertIn("Programa &lt;Teste&gt;", page)
            self.assertIn(expected, page)
            self.assertIn("Gerado pela Central de Instalação", page)
        self.assertEqual(services.format_duration(75), "1 min 15 s")
        self.assertIn("s", services.format_duration(1.25))

    def test_backups_and_version_helpers(self):
        with tempfile.TemporaryDirectory() as folder:
            backups = Path(folder)
            first = backups / "catalogo-20261216-180000-000001-antes-remover.json"
            second = backups / "catalogo-20261216-180100-000002-manual-antes-do-windows.json"
            good = [{"name": "App", "source": "app.exe", "action": "Instalar"}]
            first.write_text(json.dumps(good), encoding="utf-8")
            second.write_text(json.dumps(good + [dict(good[0], name="B")]), encoding="utf-8")
            bad = backups / "catalogo-20261216-180200-000003-antes-importar.json"
            bad.write_text("{nao e json", encoding="utf-8")
            entries = services.list_backups(backups)
            self.assertEqual(len(entries), 3)
            reasons = {entry["path"].name: entry["reason"] for entry in entries}
            self.assertEqual(reasons[first.name], "antes-remover")
            self.assertIn("manual-antes-do-windows", reasons[second.name])
            self.assertIn("Antes de remover", services.backup_reason_label("antes-remover", tr))
            self.assertIn("Manual", services.backup_reason_label("manual-antes-do-windows", tr))
            self.assertEqual(len(services.read_backup(second)), 2)
            with self.assertRaises(Exception):
                services.read_backup(bad)
        self.assertEqual(services.parse_version("v1.3.0"), (1, 3, 0))
        self.assertTrue(services.is_newer("v1.4.0", "1.3.0"))
        self.assertFalse(services.is_newer("v1.3.0", "1.3.0"))
        self.assertFalse(services.is_newer("v1.2.9", "1.3.0"))

    def test_new_translation_module_is_complete(self):
        self.assertEqual(set(TEXTOS_130["pt"]), set(TEXTOS_130["en"]))
        self.assertTrue(all(value.strip() for value in TEXTOS_130["pt"].values()))
        self.assertTrue(all(value.strip() for value in TEXTOS_130["en"].values()))


if __name__ == "__main__":
    unittest.main()
