"""Keep the artwork reproducible and offline. This test needs no GTK session."""

from pathlib import Path
import unittest
from xml.etree import ElementTree as ET

from landscape import SKY, artwork, landscape, wallpaper_svg
from shell_workspace import THEMES


class LandscapeTests(unittest.TestCase):
    def test_artwork_matches_the_documented_default(self):
        sample = Path(__file__).parent / 'docs' / 'observatory.svg'
        self.assertEqual(sample.read_text('utf-8'), wallpaper_svg())

    def test_each_palette_draws_a_self_contained_svg(self):
        self.assertEqual(set(SKY), set(THEMES))
        for theme in THEMES:
            document = wallpaper_svg(theme)
            self.assertEqual(document, wallpaper_svg(theme))
            root = ET.fromstring(document)
            self.assertEqual(root.attrib['viewBox'], '0 0 1280 800')
            self.assertLess(len(document), 100000)
            for item in root.iter():
                self.assertIn(item.tag.split('}')[-1], {
                    'svg', 'title', 'defs', 'linearGradient', 'stop', 'rect', 'path', 'circle'})
                self.assertFalse(any('href' in key for key in item.attrib))

    def test_resize_changes_placement_and_keeps_the_same_geometry(self):
        for width, height in ((800, 600), (1280, 754), (1920, 1080)):
            data = landscape('blue', width, height)
            self.assertIn(artwork('blue'), data)
            self.assertIn('stroke="none"', data)
            ET.fromstring(data)


if __name__ == '__main__':
    unittest.main()
