import unittest
from scores import read_results, rank


class ScoreTests(unittest.TestCase):
    def setUp(self):
        self.board, self.skipped = read_results()

    def test_ranking_and_tie(self):
        self.assertEqual([(n, p) for n, p, q in self.board],
                         [('Meena', 90), ('Asha', 85), ('Kabir', 75),
                          ('Divya', 70), ('Ravi', 70)])

    def test_asha_merged_and_best(self):
        self.assertEqual(self.board[1][2], {'Math': 90, 'Science': 80})

    def test_skips(self):
        self.assertEqual(self.skipped, [(5, 'Ravi', 'Science', 'Missing score'),
                                        (7, 'Meena', 'Math', 'Score 12 outside 0 to 10')])

    def test_boundaries(self):
        rows = [dict(name='Sam', quiz='Math', score=s, total=t)
                for s, t in [('0','10'), ('-1','10'), ('0','0')]]
        board, skipped = rank(rows)
        self.assertEqual(board[0][1], 0)
        self.assertEqual(len(skipped), 2)


if __name__ == '__main__':
    unittest.main()
