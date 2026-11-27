"""Engine checks: postfix arithmetic, stack safety, degree mode."""
import math
import subprocess
import sys
import unittest

import rpnEngine
from calculatorQueue import CalculatorQueue


class EngineTest(unittest.TestCase):

    def eval(self, *tokens, deg=False):
        """Feed tokens to a fresh stack and return it, failing on any error."""
        s = CalculatorQueue()
        for t in tokens:
            err = rpnEngine.apply(s, t, deg)
            self.assertIsNone(err, f"{t}: {err}")
        return s

    def test_basic(self):
        self.assertEqual(self.eval("3", "4", "+").q, [7.0])
        self.assertEqual(self.eval("2", "8", "*").q, [16.0])
        self.assertEqual(self.eval("5", "1", "-").q, [4.0])
        self.assertEqual(self.eval("9", "3", "/").q, [3.0])

    def test_power(self):
        self.assertEqual(self.eval("2", "8", "^").q, [256.0])
        self.assertEqual(self.eval("2", "8", "**").q, [256.0])

    def test_unary_and_constants(self):
        self.assertEqual(self.eval("9", "sqrt").q, [3.0])
        self.assertEqual(self.eval("4", "inv").q, [0.25])
        self.assertEqual(self.eval("5", "chs").q, [-5.0])
        self.assertAlmostEqual(self.eval("pi").q[0], math.pi)
        self.assertAlmostEqual(self.eval("e", "ln").q[0], 1.0)

    def test_degrees(self):
        self.assertAlmostEqual(self.eval("30", "sin", deg=True).q[0], 0.5)
        self.assertAlmostEqual(self.eval("0.5", "asin", deg=True).q[0], 30.0)
        self.assertAlmostEqual(self.eval("0", "sin").q[0], 0.0)

    def test_underflow_keeps_stack(self):
        s = self.eval("3")
        self.assertIsNotNone(rpnEngine.apply(s, "+"))
        self.assertEqual(s.q, [3.0])

    def test_division_by_zero_keeps_stack(self):
        s = self.eval("0")
        self.assertIsNotNone(rpnEngine.apply(s, "inv"))
        self.assertEqual(s.q, [0.0])

    def test_unknown_token_keeps_stack(self):
        s = self.eval("3")
        self.assertIsNotNone(rpnEngine.apply(s, "banana"))
        self.assertEqual(s.q, [3.0])

    def test_cli(self):
        out = subprocess.run([sys.executable, "rpnCalculator.py"],
                             input="3 4 +\nexit\n",
                             capture_output=True, text=True)
        self.assertIn("7", out.stdout)

    def test_vertical_top_last(self):
        self.assertEqual(str(self.eval("3", "4")), "3\n4")
        self.assertEqual(str(self.eval(*map(str, range(1, 7)))), "+2\n3\n4\n5\n6")


if __name__ == '__main__':
    unittest.main()
