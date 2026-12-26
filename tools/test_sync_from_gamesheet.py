"""Verify the Pages paths produced for the partner presentation."""

from pathlib import Path
import unittest

from sync_from_gamesheet import update_landing_page, update_markdown_links


class LandingPageLinksTest(unittest.TestCase):
    """Keep media, styles, documents and in-page links usable after publishing."""

    def test_schema_reference_does_not_climb_on_refresh(self) -> None:
        """Only repair the old one-level contract path in the schema index."""
        root = Path.cwd() / "GameSheet"
        page = root / "11_Technical_Architecture/schemas/README.md"
        target = "15_Decision_Records/INCREMENTAL_REDESIGN_CONTRACT.md"
        expected = f"[Contract](../../{target}#design)"
        for original in (f"[Contract](../{target}#design)", expected):
            once = update_markdown_links(original, page, root)
            self.assertEqual(once, expected)
            self.assertEqual(update_markdown_links(once, page, root), expected)
        external = f"[External](https://example.org/../{target})"
        self.assertEqual(update_markdown_links(external, page, root), external)

    def test_asset_and_document_paths(self) -> None:
        """Map browser assets to Pages and documents to their GitHub views."""
        source = Path.cwd() / "GameSheet"
        html = (
            '<link rel="stylesheet" href="partner-site.css">'
            '<video poster="outputs/preview.webp"><source src="outputs/demo.mp4">'
            '<track src="demo.en.vtt"></video>'
            '<a href="outputs/demo.mp4">Recording</a>'
            '<a href="../MASTER_GAME_DESIGN.md">Design</a>'
            '<a href="#play">Play</a>'
        )
        result = update_landing_page(html, source)
        prefix = "design/17_Game_Presentation/"
        self.assertIn(f'href="{prefix}partner-site.css"', result)
        self.assertIn(f'poster="{prefix}outputs/preview.webp"', result)
        self.assertIn(f'src="{prefix}outputs/demo.mp4"', result)
        self.assertIn(f'src="{prefix}demo.en.vtt"', result)
        self.assertIn(f'href="{prefix}outputs/demo.mp4"', result)
        self.assertIn("/blob/main/design/MASTER_GAME_DESIGN.md", result)
        self.assertIn('href="#play"', result)


if __name__ == "__main__":
    unittest.main()
