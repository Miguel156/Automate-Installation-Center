import ast
import re
import unittest
from pathlib import Path
from textos_130 import TEXTOS_130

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
        base_translations = constant_assignment(cls.source, "TRANSLATIONS")
        cls.translations = {
            lang: {**base_translations[lang], **TEXTOS_130[lang]}
            for lang in ("pt", "en")
        }

    def test_version_is_correct(self):
        self.assertEqual(constant_assignment(self.source, "VERSION"), "1.3.0")
        self.assertNotIn("0.9.0", self.source)

    def test_build_uses_the_same_version(self):
        import compilar

        self.assertEqual(compilar.app_version(), "1.3.0")

    def test_version_110_features_are_present(self):
        self.assertEqual(constant_assignment(self.source, "MAX_AUTO_BACKUPS"), 20)
        for snippet in (
            "def _build_more_menu",
            "def _build_item_context_menu",
            "def _create_auto_backup",
            "def restore_latest_backup",
            "def undo_remove",
            "def open_help",
            "def open_about",
            "def _diagnostics_text",
            "<Control-b>",
            "<Control-i>",
            "<Control-l>",
            "<Control-e>",
            "<Control-z>",
            "<Delete>",
            "<F1>",
            "<Alt-m>",
        ):
            self.assertIn(snippet, self.source)
        for key in (
            "menu_catalog",
            "menu_item",
            "menu_restore_backup",
            "menu_open_logs",
            "menu_create_shortcuts",
            "menu_remove",
            "ctx_configure",
            "ctx_reveal_source",
            "ctx_copy_source",
            "ctx_move_up",
            "ctx_move_down",
            "help_window_title",
            "about_window_title",
            "btn_undo_remove",
            "btn_open_folder",
            "msg_backup_saved",
            "msg_source_copied",
        ):
            self.assertIn(key, self.translations["pt"])
            self.assertIn(key, self.translations["en"])

    def test_version_120_tutorial_features_are_present(self):
        import tutorial_central

        self.assertIn("TUTORIAL_FILE=ROOT/'tutorial.json'", self.source)
        for snippet in (
            "def tutorial_welcome_seen",
            "def mark_tutorial_welcome_seen",
            "def tutorial_sections",
            "def tour_steps",
            "def _maybe_show_first_run_tutorial",
            "def open_tutorial",
            "def start_guided_tour",
            "def _show_tour_step",
            "def _end_guided_tour",
        ):
            self.assertIn(snippet, self.source)
        for key in (
            "menu_tutorial",
            "tutorial_window_title",
            "tutorial_question_first",
            "tutorial_btn_start",
            "tutorial_btn_no",
            "help_btn_tutorial",
            "tour_window_title",
            "tour_btn_next",
            "tour_btn_done",
            "tour_btn_exit",
            "tour_finished",
        ):
            self.assertIn(key, self.translations["pt"])
            self.assertIn(key, self.translations["en"])
        sections = tutorial_central.TUTORIAL_SECTIONS
        steps = tutorial_central.TOUR_STEPS
        self.assertEqual(set(sections), {"pt", "en"})
        self.assertEqual(set(steps), {"pt", "en"})
        self.assertEqual(len(sections["pt"]), len(sections["en"]))
        self.assertGreaterEqual(len(sections["pt"]), 8)
        for lang in ("pt", "en"):
            self.assertGreaterEqual(len(steps[lang]), 7)
            for section in sections[lang]:
                self.assertTrue(section["title"].strip())
                self.assertTrue(section.get("intro", "").strip())
                self.assertGreaterEqual(len(section["bullets"]), 3)
                self.assertTrue(all(bullet.strip() for bullet in section["bullets"]))
            for step in steps[lang]:
                self.assertTrue(step["title"].strip())
                self.assertTrue(step["body"].strip())
        self.assertEqual([s["target"] for s in steps["pt"]], [s["target"] for s in steps["en"]])
        self.assertTrue(any("1.3.0" in section["title"] for section in sections["pt"]))
        self.assertTrue(any("1.3.0" in section["title"] for section in sections["en"]))

    def test_version_130_features_are_present(self):
        for snippet in (
            "INTERFACE_FILE=ROOT/'interface.json'",
            "HISTORY_FILE=ROOT/'historico.json'",
            "KITS_FILE=ROOT/'kits.json'",
            "CATALOG_STATE_FILE=ROOT/'catalogo_ativo.json'",
            "def _choose_interface",
            "def _visible_indices",
            "def _choose_view",
            "def _open_item_editor",
            "def open_profiles_manager",
            "def _add_paths",
            "def _show_batch_dialog",
            "def add_folder",
            "def simulate_selected",
            "def open_history",
            "def retry_failed",
            "def open_log_viewer",
            "def open_backups_center",
            "def _restore_backup_file",
            "def open_kits",
            "def open_catalog",
            "def save_catalog_as",
            "def export_report",
            "def check_updates",
            "def _create_labeled_backup",
            "def _navigate_cards",
            "<Control-f>",
            "<Left>",
            "<space>",
            "services.preflight_jobs",
            "services.simulate_jobs",
            "services.build_report",
            "services.latest_release",
        ):
            self.assertIn(snippet, self.source)
        for key in (
            "interface_basic",
            "interface_advanced",
            "filter_selected",
            "view_compact",
            "btn_show_advanced",
            "btn_suggest_profile",
            "profiles_window_title",
            "preflight_title",
            "history_window_title",
            "simulate_window_title",
            "log_viewer_title",
            "backups_window_title",
            "kits_window_title",
            "catalog_saved",
            "report_saved",
            "update_title",
            "btn_retry_failures",
            "help_search",
        ):
            self.assertIn(key, self.translations["pt"])
            self.assertIn(key, self.translations["en"])

    def test_translations_are_complete(self):
        pt = set(self.translations["pt"])
        en = set(self.translations["en"])
        self.assertEqual(pt, en)
        used = set(re.findall(r"tr\(['\"]([a-z0-9_]+)['\"]", self.source))
        used |= set(re.findall(r"tr\(['\"]([a-z0-9_]+)['\"]", PROFILES.read_text(encoding="utf-8")))
        used |= set(re.findall(r"tr\(['\"]([a-z0-9_]+)['\"]", (ROOT / "servicos_130.py").read_text(encoding="utf-8")))
        # Prefixos usados com concatenação dinâmica (tr('interface_' + mode), etc.).
        used = {key for key in used if not key.endswith("_")}
        self.assertFalse(used - pt, f"Chaves sem tradução: {sorted(used - pt)}")
        self.assertEqual(set(TEXTOS_130["pt"]), set(TEXTOS_130["en"]))
        self.assertTrue(all(value.strip() for value in TEXTOS_130["pt"].values()))
        self.assertTrue(all(value.strip() for value in TEXTOS_130["en"].values()))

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
