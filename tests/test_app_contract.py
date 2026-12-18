import ast
import re
import unittest
from pathlib import Path
from textos_130 import TEXTOS_130
from textos_131 import TEXTOS_131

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
            lang: {**base_translations[lang], **TEXTOS_130[lang], **TEXTOS_131[lang]}
            for lang in ("pt", "en")
        }

    def test_version_is_correct(self):
        self.assertEqual(constant_assignment(self.source, "VERSION"), "1.3.3")
        self.assertNotIn("0.9.0", self.source)

    def test_build_uses_the_same_version(self):
        import compilar

        self.assertEqual(compilar.app_version(), "1.3.3")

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

    def test_version_131_features_are_present(self):
        import tutorial_central

        self.assertIn("from textos_131 import TEXTOS_131", self.source)
        self.assertIn("VAULT_FILE=ROOT/'cofre_senhas.json'", self.source)
        for snippet in (
            "def _ensure_vault_unlocked",
            "def _vault_password_dialog",
            "def _items_for_storage",
            "def _prepare_loaded_items",
            "def _vault_startup_check",
            "def _start_tutorial_lock",
            "def _stop_tutorial_lock",
            "def open_tutorial(self,first_run=False,advanced=False)",
            "def advanced_tutorial_sections",
            "icones.icon_path_for_item(item,ICONS)",
            "cripto.tokenize_items(self.items,self._vault_key)",
            "cripto.normalize_items(data)",
            "self._lock_main_window()",
            "self._release_main_lock()",
        ):
            self.assertIn(snippet, self.source)
        # Cobertura do tutorial Avançado e paridade PT/EN.
        advanced = tutorial_central.ADVANCED_TUTORIAL_SECTIONS
        self.assertEqual(set(advanced), {"pt", "en"})
        self.assertEqual(len(advanced["pt"]), len(advanced["en"]))
        self.assertGreaterEqual(len(advanced["pt"]), 15)
        for lang in ("pt", "en"):
            for section in advanced[lang]:
                self.assertTrue(section["title"].strip())
                self.assertTrue(section["intro"].strip())
                self.assertGreaterEqual(len(section["bullets"]), 3)
                self.assertTrue(all(b.strip() for b in section["bullets"]))
        pt_text = " ".join(s["title"] + " " + s["intro"] + " " + " ".join(s["bullets"]) for s in advanced["pt"]).lower()
        en_text = " ".join(s["title"] + " " + s["intro"] + " " + " ".join(s["bullets"]) for s in advanced["en"]).lower()
        for word in ("busca", "filtros", "histórico", "backups", "kits", "perfis", "relatório", "atualizações", "cofre", "ícone", "senha mestra", "aes-256-gcm", "argon2id"):
            self.assertIn(word, pt_text)
        for word in ("search", "filters", "history", "backups", "kits", "profiles", "report", "updates", "vault", "icon", "master password", "aes-256-gcm", "argon2id"):
            self.assertIn(word, en_text)
        self.assertIn("TUTORIAL_SECTIONS[\"pt\"].append", (ROOT / "tutorial_central.py").read_text(encoding="utf-8"))
        for key in (
            "menu_advanced_tutorial",
            "tutorial_advanced_help_btn",
            "tutorial_advanced_window_title",
            "tutorial_advanced_subtitle",
            "vault_title",
            "vault_create_intro",
            "vault_unlock_intro",
            "vault_master_password",
            "vault_confirm_password",
            "vault_show_password",
            "vault_btn_create",
            "vault_btn_unlock",
            "vault_wrong_password",
            "vault_min_length",
            "vault_mismatch",
            "vault_created_status",
            "vault_unlocked_status",
            "vault_locked_status",
            "vault_backup_migrated",
        ):
            self.assertIn(key, self.translations["pt"])
            self.assertIn(key, self.translations["en"])
        self.assertIn("from argon2.low_level import Type, hash_secret_raw", (ROOT / "cripto_senhas.py").read_text(encoding="utf-8"))
        self.assertIn("AESGCM", (ROOT / "cripto_senhas.py").read_text(encoding="utf-8"))
        self.assertIn("SHGetFileInfoW", (ROOT / "icones_aplicativos.py").read_text(encoding="utf-8"))

    def test_security_policy_is_present_and_linked(self):
        policy = (ROOT / "SECURITY.md").read_text(encoding="utf-8")
        for snippet in (
            "Política de Segurança / Security Policy",
            "security/advisories/new",
            "Report a vulnerability",
            "1.3.3",
            "AES-256-GCM",
            "Argon2id",
            "cofre_senhas.json",
            "90 dias",
            "90 calendar days",
            "Não abra uma issue pública",
            "Do not open a public issue",
        ):
            self.assertIn(snippet, policy)
        for readme in ("README.md", "README.en.md"):
            self.assertIn("SECURITY.md", (ROOT / readme).read_text(encoding="utf-8"))

    def test_version_132_tour_window_is_fixed_and_locked(self):
        import tutorial_central

        for snippet in (
            "def _geometry_bounds",
            "def _force_locked_window_position",
            "def _lock_tour_card(self,focus=False):",
            "def _on_tour_configure(self,event=None):",
            "def _apply_tour_lock(self):",
            "self._tour_geometry=f'{cw}x{ch}+{int(x)}+{int(y)}'",
            "w.bind('<Configure>',self._on_tour_configure,add='+')",
            "self._force_locked_window_position(w,target)",
            "self._tour_lock_after=self.after(15,self._apply_tour_lock)",
            "self._tour_track_job=self.after(120,self._track_tour_position)",
            "self._lock_tour_card()",
        ):
            self.assertIn(snippet, self.source)
        self.assertIn("for attr in ('_tour_track_job','_tour_lock_after'):", self.source)
        self.assertIn("self._release_main_lock()", self.source)
        # A trava cobre os dois caminhos: o tutorial geral e o tutorial Avançado usam o mesmo tour,
        # e o card só é liberado em _end_guided_tour (Concluir, Sair do tutorial, Esc ou X).
        sections = tutorial_central.TUTORIAL_SECTIONS
        self.assertEqual(len(sections["pt"]), len(sections["en"]))
        self.assertGreaterEqual(len(sections["pt"]), 11)
        self.assertIn("Novidades da versão 1.3.2: tour guiado fixo e travado", [s["title"] for s in sections["pt"]])
        self.assertIn("What's new in version 1.3.2: fixed and locked guided tour", [s["title"] for s in sections["en"]])
        advanced = tutorial_central.ADVANCED_TUTORIAL_SECTIONS
        self.assertEqual(len(advanced["pt"]), 15)
        self.assertEqual(len(advanced["en"]), 15)
        pt_adv = " ".join(" ".join(s["bullets"]) for s in advanced["pt"]).lower()
        en_adv = " ".join(" ".join(s["bullets"]) for s in advanced["en"]).lower()
        self.assertIn("tour guiado também trava o cartão", pt_adv)
        self.assertIn("guided tour also locks its card", en_adv)
        for readme in ("README.md", "README.en.md"):
            content = (ROOT / readme).read_text(encoding="utf-8")
            self.assertIn("1.3.2", content)
            self.assertIn("SECURITY.md", content)

    def test_version_133_highlights_are_red_and_stable(self):
        import interface_central as ui
        import tutorial_central

        self.assertEqual(ui.PALETTES["light"]["tour_highlight"], "#D32F2F")
        self.assertEqual(ui.PALETTES["dark"]["tour_highlight"], "#FF5252")
        self.assertEqual(set(ui.PALETTES["light"]), set(ui.PALETTES["dark"]))
        for snippet in (
            "VERSION = '1.3.3'",
            "self._tour_highlight_signature=None",
            "h.configure(bg=THEME['tour_highlight'])",
            "def _position_tour_highlight",
            "signature=(int(x),int(y),int(w),int(hgt))",
            "if signature==getattr(self,'_tour_highlight_signature',None):",
            "specs=[(x,y,w,t),(x,y+hgt-t,w,t),(x,y,t,hgt),(x+w-t,y,t,hgt)]",
            "self._tour_highlight_signature=signature",
        ):
            self.assertIn(snippet, self.source)
        self.assertGreaterEqual(self.source.count("self._tour_highlight_signature=None"), 3)
        self.assertIn("t=4", self.source)
        sections = tutorial_central.TUTORIAL_SECTIONS
        self.assertEqual(len(sections["pt"]), len(sections["en"]))
        self.assertGreaterEqual(len(sections["pt"]), 12)
        self.assertIn("Novidades da versão 1.3.3: caixas de destaque vermelhas e sem piscar", [s["title"] for s in sections["pt"]])
        self.assertIn("What's new in version 1.3.3: red, non-blinking highlight boxes", [s["title"] for s in sections["en"]])
        advanced = tutorial_central.ADVANCED_TUTORIAL_SECTIONS
        self.assertEqual(len(advanced["pt"]), 15)
        self.assertEqual(len(advanced["en"]), 15)
        self.assertIn("caixas de destaque", " ".join(" ".join(s["bullets"]) for s in advanced["pt"]).lower())
        self.assertIn("highlight boxes", " ".join(" ".join(s["bullets"]) for s in advanced["en"]).lower())
        for readme in ("README.md", "README.en.md"):
            content = (ROOT / readme).read_text(encoding="utf-8")
            self.assertIn("1.3.3", content)
        self.assertIn("1.3.3", (ROOT / "SECURITY.md").read_text(encoding="utf-8"))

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
