"""The interactive loop: a thin cmd.Cmd shell around the RPN stack."""
import cmd

import calculatorQueue
import rpnEngine


class CalculatorLoop(cmd.Cmd):

    intro = ("RPN calculator -- one or more tokens per line.\n"
             "  ops: + - * / ^ ** sqrt ln log exp inv chs sin cos tan asin acos atan pi e\n"
             "  cmd: switch drop clear stack deg rad exit")
    prompt = '>>'

    def __init__(self):
        super().__init__()
        self.stack = calculatorQueue.CalculatorQueue()
        self.deg = False

    def default(self, line):
        """Evaluate the line token by token, stopping at the first error."""
        for token in line.split():
            err = rpnEngine.apply(self.stack, token, self.deg)
            if err:
                print(err)
                return

    def postcmd(self, stop, line):
        """Echo the stack, marking degree mode only when it is on."""
        if not stop:
            print(("DEG " if self.deg else "") + str(self.stack))
        return stop

    def emptyline(self):
        return

    def do_exit(self, line):
        """Exit calculator"""
        return True

    do_EOF = do_exit

    def do_clear(self, line):
        """Empty the stack"""
        self.stack.clear()

    def do_drop(self, line):
        """Drop the top value"""
        if self.stack.empty():
            print("stack is empty")
        else:
            self.stack.get()

    def do_switch(self, line):
        """Swap the top two values"""
        if len(self.stack.q) < 2:
            print("need 2 values")
        else:
            a, b = self.stack.get(), self.stack.get()
            self.stack.push(a)
            self.stack.push(b)

    def do_stack(self, line):
        """Print the whole stack vertically, top (1) on the last line"""
        n = len(self.stack.q)
        rows = (f"{n - i:>2}: {calculatorQueue.fmt(v)}"
                for i, v in enumerate(self.stack.q))
        print("\n".join(rows) or "(empty)")

    def do_deg(self, line):
        """Degrees mode"""
        self.deg = True

    def do_rad(self, line):
        """Radians mode"""
        self.deg = False
