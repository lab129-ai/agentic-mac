import unittest

from shop import page, search


class Search(unittest.TestCase):
    def test_finds_a_part_of_the_name(self):
        self.assertEqual([p["name"] for p in search("app")], ["Apples"])

    def test_an_empty_search_shows_everything(self):
        self.assertEqual(len(search("")), 5)

    def test_the_page_shows_prices(self):
        self.assertIn("Bread: 3.20 EUR", page("bread"))
