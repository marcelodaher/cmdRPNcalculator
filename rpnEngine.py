"""RPN evaluation: the operator tables and how a token is applied."""
import math
import operator


# 0-arity tokens: constants
CONST = {'pi': math.pi, 'e': math.e}

# token -> (arity, function)
OPS = {
    '+': (2, operator.add),
    '-': (2, operator.sub),
    '*': (2, operator.mul),
    '/': (2, operator.truediv),
    '^': (2, math.pow),
    '**': (2, math.pow),
    'sqrt': (1, math.sqrt),
    'ln': (1, math.log),
    'log': (1, math.log10),
    'exp': (1, math.exp),
    'inv': (1, lambda x: 1 / x),
    'chs': (1, operator.neg),
}

# token -> (function, inverse?) -- degrees are converted around these
TRIG = {
    'sin': (math.sin, False), 'cos': (math.cos, False), 'tan': (math.tan, False),
    'asin': (math.asin, True), 'acos': (math.acos, True), 'atan': (math.atan, True),
}


def _trig(fn, inverse, deg):
    """Wrap a trig function so it speaks degrees when deg mode is on."""
    if not deg:
        return fn
    if inverse:
        return lambda x: math.degrees(fn(x))
    return lambda x: fn(math.radians(x))


def apply(stack, token, deg=False):
    """Apply one token to stack; return an error message or None."""
    if token in CONST:
        stack.push(CONST[token])
        return None
    if token in TRIG:
        return _run(stack, 1, _trig(*TRIG[token], deg))
    if token in OPS:
        arity, fn = OPS[token]
        return _run(stack, arity, fn)
    try:
        stack.push(float(token))
    except ValueError:
        return f"unknown token: {token}"
    return None


def _run(stack, arity, fn):
    """Run fn on the top arity values; never leave the stack half-popped."""
    if len(stack.q) < arity:
        return f"need {arity} value(s), stack has {len(stack.q)}"
    args = [stack.get() for _ in range(arity)][::-1]
    try:
        stack.push(fn(*args))
    except (ArithmeticError, ValueError) as e:
        stack.q.extend(args)
        return f"{type(e).__name__}: {e}"
    return None
