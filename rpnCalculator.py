#!/usr/bin/env python3
"""Entry point for the RPN calculator."""
import calculatorLoop


def main():
    """Run the loop; Ctrl+C at the prompt exits cleanly instead of tracebacking."""
    try:
        calculatorLoop.CalculatorLoop().cmdloop()
    except KeyboardInterrupt:
        print()


if __name__ == "__main__":
    main()
