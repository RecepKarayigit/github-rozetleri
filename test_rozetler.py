import unittest

from rozetler import parse


class ParseTest(unittest.TestCase):
    def test_tier_belongs_to_its_own_badge(self):
        html = (
            '<details data-achievement-slug="quickdraw"></details>'
            '<details data-achievement-slug="pull-shark">'
            '<span class="achievement-tier-label--bronze px-2">x2</span></details>'
        )
        self.assertEqual(parse(html), [("quickdraw", 1), ("pull-shark", 2)])

    def test_empty_page(self):
        self.assertEqual(parse("<html></html>"), [])


if __name__ == "__main__":
    unittest.main()