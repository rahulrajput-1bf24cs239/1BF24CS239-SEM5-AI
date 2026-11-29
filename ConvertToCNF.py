
from sympy import symbols, Not, And, Or, Implies
from sympy.logic.boolalg import to_cnf

# Define propositions
P, Q, R = symbols('P Q R')

# Given FOL-style logical expression
expression = Implies(P, Q)

print("Original Expression:")
print(expression)

# Step 1: Eliminate implication
step1 = expression.replace(
    lambda x: isinstance(x, Implies),
    lambda x: Or(Not(x.args[0]), x.args[1])
)

print("\nAfter eliminating implication:")
print(step1)

# Step 2: Convert into CNF
cnf = to_cnf(expression, simplify=True)

print("\nConjunctive Normal Form:")
print(cnf)
