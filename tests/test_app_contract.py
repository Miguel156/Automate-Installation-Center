import ast
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAIN = ROOT / "central_instalacao_visual.py"
PROFILES = ROOT / "perfis_instalacao.py"


def constant_assignment(source, name):
    tree = ast.parse(source)
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
            isinstance(target, ast.Name) and target.id == name
            for target in node.targets
        ):
            return ast.literal_eval(node.value)
    raise AssertionError(f"Constante {name} não encontrada")


class AppContractTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = MAIN.read_text(encoding="utf-8")
        cls.translations = constant_assignment(cls.source, "TRANSLATIONS")

    def test_version_is_correct(self):
        self.assertEqual(constant_assignment(self.source, "VERSION"), "1.0.0")
        self.assertNotIn("0.9.0", self.source)

    def test_build_uses_the_same_version(self):
        import compilar

        self.assertEqual(compilar.app_version(), "1.0.0")

    def test_translations_are_complete(self):
        pt = set(self.translations["pt"])
        en = set(self.translations["en"])
        self.assertEqual(pt, en)
        used = set(re.findall(r"tr\(['\"]([a-z0-9_]+)['\"]", self.source))
        used |= set(re.findall(r"tr\(['\"]([a-z0-9_]+)['\"]", PROFILES.read_text(encoding="utf-8")))
        self.assertFalse(used - pt, f"Chaves sem tradução: {sorted(used - pt)}")

    def test_color_picker_was_removed(self):
        self.assertNotIn("colorchooser", self.source)
        self.assertNotIn("askcolor", self.source)
        self.assertNotIn("open_appearance_window", self.source)

    def test_theme_is_persisted_by_name_only(self):
        self.assertIn("TEMA_FILE=ROOT/'tema.json'", self.source)
        self.assertIn("write_json(TEMA_FILE,{'theme':name})", self.source)
        self.assertNotIn("save_custom_palette", self.source)

    def test_icon_assets_exist(self):
        self.assertTrue((ROOT / "assets" / "central.ico").is_file())
        self.assertTrue((ROOT / "assets" / "icone.png").is_file())


if __name__ == "__main__":
    unittest.main()
