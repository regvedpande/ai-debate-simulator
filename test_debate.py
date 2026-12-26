import unittest
from unittest.mock import patch
from debate_simulator import DebateError, run_debate, generate_argument


class DebateTests(unittest.TestCase):
    @patch("debate_simulator.generate_argument", side_effect=["one", "two", "three", "four"])
    def test_round_order(self, generate):
        self.assertEqual(run_debate("Education", 2), [
            ("Optimist", "one"), ("Skeptic", "two"),
            ("Optimist", "three"), ("Skeptic", "four"),
        ])
        self.assertEqual(generate.call_args_list[1].args[2], "one")

    def test_empty_topic(self):
        with self.assertRaises(DebateError):
            run_debate(" ")

    @patch.dict("os.environ", {"GEMINI_API_KEY": ""})
    def test_missing_key(self):
        with self.assertRaises(DebateError):
            generate_argument("Education", "optimist")


if __name__ == "__main__":
    unittest.main()
