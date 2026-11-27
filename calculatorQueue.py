"""A LIFO stack of floats: the calculator's value store."""


def fmt(x):
    """Calculator display format: 10 significant digits, never '-0'."""
    return "0" if x == 0 else "%.10g" % x


class CalculatorQueue:
    """A LIFO Queue to keep number data (the name predates the stack)."""

    def __init__(self):
        self.q = []

    def __str__(self):
        """Show the top four values, deepest last."""
        if self.empty():
            return "(empty)"
        shown = " ".join(fmt(v) for v in reversed(self.q[-4:]))
        return shown + (f"   +{len(self.q) - 4}" if len(self.q) > 4 else "")

    def push(self, number):
        """Method to add elements to the top of the stack"""
        self.q.append(number)

    def get(self):
        """Method to pop and return the top element"""
        return self.q.pop()

    def clear(self):
        """Method to empty the stack"""
        self.q = []

    def empty(self):
        return 0 == len(self.q)
