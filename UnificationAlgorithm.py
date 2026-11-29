
def is_variable(x):
    return isinstance(x, str) and x.startswith("?")


def occurs_check(var, expr, subst):

    expr = substitute(expr, subst)

    if var == expr:
        return True

    if isinstance(expr, tuple):
        return any(occurs_check(var, x, subst) for x in expr)

    return False


def substitute(expr, subst):

    if is_variable(expr) and expr in subst:
        return substitute(subst[expr], subst)

    if isinstance(expr, tuple):
        return tuple(substitute(x, subst) for x in expr)

    return expr


def unify(x, y, subst):

    x = substitute(x, subst)
    y = substitute(y, subst)

    # Same expression
    if x == y:
        return subst

    # First expression is variable
    if is_variable(x):
        if occurs_check(x, y, subst):
            return None

        subst[x] = y
        return subst

    # Second expression is variable
    if is_variable(y):
        if occurs_check(y, x, subst):
            return None

        subst[y] = x
        return subst

    # Both are compound expressions
    if isinstance(x, tuple) and isinstance(y, tuple):

        if len(x) != len(y):
            return None

        for a, b in zip(x, y):
            subst = unify(a, b, subst)

            if subst is None:
                return None

        return subst

    # Different constants or structures
    return None


# Example
x = ("P", "?x", "a")
y = ("P", "b", "?y")

result = unify(x, y, {})

if result is not None:
    print("Unification successful!")
    print("MGU:", result)
else:
    print("Unification failed!")
