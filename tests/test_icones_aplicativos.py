import sys
import tempfile
import unittest
from pathlib import Path

import icones_aplicativos as icones


class AppIconsTest(unittest.TestCase):
    def test_source_priority_prefers_extracted_portable_then_inner_then_source(self):
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            dest = base / "dest"
            dest.mkdir()
            portable = dest / "programa.exe"
            inner = dest / "instalador.exe"
            source = base / "origem.exe"
            archive = base / "pacote.zip"
            for path in (portable, inner, source, archive):
                path.write_bytes(b"x")
            item = {"dest": str(dest), "portable": "programa.exe", "inner": "instalador.exe", "source": str(source)}
            self.assertEqual(icones.icon_source_for_item(item), portable)
            item.pop("portable")
            self.assertEqual(icones.icon_source_for_item(item), inner)
            item.pop("inner")
            self.assertEqual(icones.icon_source_for_item(item), source)
            self.assertEqual(icones.icon_source_for_item({"source": str(archive)}), None)
            item = {"dest": str(dest), "portable": "nao-existe.exe", "source": str(base / "nao-existe.exe")}
            self.assertIsNone(icones.icon_source_for_item(item))
            self.assertIsNone(icones.icon_source_for_item(None))

    def test_cache_name_is_stable_and_changes_with_file_version(self):
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            exe = base / "app.exe"
            exe.write_bytes(b"v1")
            cache = base / "cache"
            first = icones.cache_path_for(exe, cache)
            self.assertTrue(first.name.startswith("auto-"))
            self.assertEqual(first.suffix, ".png")
            self.assertEqual(first, icones.cache_path_for(exe, cache))
            exe.write_bytes(b"v2-conteudo-maior")
            second = icones.cache_path_for(exe, cache)
            self.assertNotEqual(first, second)

    def test_icon_path_for_item_returns_none_without_supported_source(self):
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            archive = base / "pacote.zip"
            archive.write_bytes(b"x")
            self.assertIsNone(icones.icon_path_for_item({"source": str(archive)}, base / "cache"))
            self.assertIsNone(icones.icon_path_for_item({"source": str(base / "sumiu.exe")}, base / "cache"))

    def test_windows_extracts_and_caches_real_executable_icon(self):
        if sys.platform != "win32":
            self.skipTest("Extração de ícones disponível apenas no Windows")
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            source = Path(sys.executable)
            target = base / "icone.png"
            if not icones.extract_icon_to_png(source, target):
                self.skipTest("O executável do Python atual não tem ícone extraível neste ambiente")
            self.assertTrue(target.is_file())
            from PIL import Image

            with Image.open(target) as image:
                self.assertEqual(image.format, "PNG")
                self.assertEqual(image.mode, "RGBA")
                self.assertLessEqual(max(image.size), 64)
                self.assertEqual(image.getchannel("A").getextrema(), (0, 255))
            cache = base / "cache"
            item = {"source": str(source)}
            first = icones.icon_path_for_item(item, cache)
            second = icones.icon_path_for_item(item, cache)
            self.assertIsNotNone(first)
            self.assertEqual(first, second)
            self.assertTrue(first.is_file())
            self.assertEqual(first.read_bytes(), target.read_bytes())
            self.assertEqual(list(path.name for path in cache.glob("auto-*.png")), [first.name])

    def test_windows_extraction_fails_gracefully_for_non_icon_file(self):
        if sys.platform != "win32":
            self.skipTest("Windows API")
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            target = base / "icone.png"
            self.assertFalse(icones.extract_icon_to_png(base / "nao-existe.exe", target))
            self.assertFalse(target.exists())


if __name__ == "__main__":
    unittest.main()
