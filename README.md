# cmdRPNcalculator

A reverse-polish (RPN) calculator for the terminal. Python 3, standard library only.

- `calculatorQueue.py` — the LIFO stack of numbers
- `rpnEngine.py` — operator tables and token evaluation
- `calculatorLoop.py` — the interactive loop, built on Python's `cmd` module
- `rpnCalculator.py` — entry point
- `test_rpn.py` — engine tests

## Run

```sh
$ python3 -m venv .venv && .venv/bin/activate
$ python3 rpnCalculator.py
```

## Use

One or more tokens per line, postfix order. The stack prints vertically, top value on the last line:

```
>> 3
3
>> 4
4
3
>> +
7
>> 2 8 ^
256
7
>> deg
DEG 256
7
>> 30 sin
DEG 0.5
256
7
```

Operators: `+ - * / ^ ** sqrt ln log exp inv chs sin cos tan asin acos atan`, constants `pi e`.

Commands: `switch` (swap top two), `drop`, `clear`, `stack` (full stack), `deg` / `rad`, `exit`.

Trig functions read and return degrees after `deg`, radians otherwise.

## Test

```sh
$ python3 -m unittest test_rpn -v
```
