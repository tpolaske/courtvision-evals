import unittest
from unittest.mock import patch

import bracketology as game


class BubbleTest(unittest.TestCase):
    def setUp(self):
        self.profiles = game.load_profiles()

    def test_baseline(self):
        self.assertEqual(game.by_net(self.profiles), list("GCHE"))
        self.assertIn("NET: 2/4", game.reveal(self.profiles, None))

    def test_blind_input(self):
        with patch.object(game, "read_csv", side_effect=AssertionError):
            text = game.prompt(self.profiles)
            game.by_net(self.profiles)
        for row in game.read_csv("outcomes.csv"):
            self.assertNotIn(row["team"], text)
        self.assertNotIn("2025", text)

    def test_order_does_not_matter(self):
        for ids in ("BCFG", "GFCB"):
            self.assertIn("Submitted: 4/4", game.reveal(self.profiles, list(ids)))

    def test_opposite(self):
        self.assertIn("Submitted: 0/4", game.reveal(self.profiles, list("ADEH")))

    def test_invalid(self):
        for ids in ("AAAA", "ABCDX", "ABC", "ABCZ", ""):
            with self.subTest(ids=ids), self.assertRaises(ValueError):
                game.reveal(self.profiles, list(ids))


if __name__ == "__main__":
    unittest.main()
