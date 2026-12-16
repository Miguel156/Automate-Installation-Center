import re
import unittest

from interface_central import CONTRAST_PAIRS, PALETTES, THEMES, contrast_ratio


class FixedPalettesTest(unittest.TestCase):
    def test_two_official_themes_exist(self):
        self.assertEqual(THEMES, ("light", "dark"))
        self.assertEqual(set(PALETTES), set(THEMES))

    def test_themes_share_the_same_tokens(self):
        self.assertEqual(set(PALETTES["light"]), set(PALETTES["dark"]))

    def test_colors_are_fixed_hex_values(self):
        for name, palette in PALETTES.items():
            for token, value in palette.items():
                with self.subTest(theme=name, token=token):
                    self.assertRegex(value, r"^#[0-9A-F]{6}$")

    def test_text_pairs_meet_wcag_aa(self):
        for name, palette in PALETTES.items():
            for foreground, background in CONTRAST_PAIRS:
                with self.subTest(theme=name, pair=(foreground, background)):
                    ratio = contrast_ratio(palette[foreground], palette[background])
                    self.assertGreaterEqual(
                        ratio,
                        4.5,
                        f"{name}: {foreground} sobre {background} = {ratio:.2f}",
                    )

    def test_contrast_helper_bounds(self):
        self.assertAlmostEqual(contrast_ratio("#000000", "#FFFFFF"), 21.0, places=1)
        self.assertEqual(contrast_ratio("#0B6B66", "#0B6B66"), 1.0)


if __name__ == "__main__":
    unittest.main()
