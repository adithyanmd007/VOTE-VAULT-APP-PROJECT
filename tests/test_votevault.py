import os
import unittest
from unittest.mock import patch
from election_core import register_candidates, votetracking, show_results


class TestVoteVault(unittest.TestCase):

    @patch("builtins.input", side_effect=["2", "alice", "BOB"])
    def test_register_candidates(self, mock_input):
        candidates = register_candidates()
        self.assertEqual(candidates, {"Alice": 0, "Bob": 0})

    @patch("builtins.input", side_effect=["101", "Alice", "101", "102", "Charlie", "END"])
    def test_votetracking_duplicate_and_invalid(self, mock_input):
        candidates = {"Alice": 0, "Bob": 0}
        total = votetracking(candidates)
        self.assertEqual(total, 1)
        self.assertEqual(candidates["Alice"], 1)
        self.assertEqual(candidates["Bob"], 0)

    def test_show_results_winner(self):
        test_file = "test_results.txt"
        candidates = {"Alice": 3, "Bob": 1}
        show_results(candidates, 4, filename=test_file)

        self.assertTrue(os.path.exists(test_file))
        f = open(test_file, "r")
        data = f.read()
        f.close()
        self.assertIn("Winner: Alice", data)
        os.remove(test_file)

    def test_show_results_tie(self):
        test_file = "test_tie_results.txt"
        candidates = {"Alice": 2, "Bob": 2}
        show_results(candidates, 4, filename=test_file)

        f = open(test_file, "r")
        data = f.read()
        f.close()
        self.assertIn("Winner: Alice & Bob", data)
        os.remove(test_file)

    def test_show_results_zero_votes(self):
        test_file = "test_zero_results.txt"
        candidates = {"Alice": 0, "Bob": 0}
        show_results(candidates, 0, filename=test_file)

        f = open(test_file, "r")
        data = f.read()
        f.close()
        self.assertEqual(data, "No Votes were cast")
        os.remove(test_file)


if __name__ == "__main__":
    unittest.main()
