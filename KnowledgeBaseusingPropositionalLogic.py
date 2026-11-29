
from itertools import product

# Propositions: P, Q, R

def check_kb(P, Q, R):

    rule1 = (not P) or Q       # P -> Q
    rule2 = (not Q) or R       # Q -> R
    fact = P                   # P is true

    return rule1 and rule2 and fact


def check_query(P, Q, R):

    return R                   # Query: R


def entailment():

    symbols = ['P', 'Q', 'R']

    entailed = True

    for values in product([False, True], repeat=3):

        P, Q, R = values

        kb = check_kb(P, Q, R)
        query = check_query(P, Q, R)

        print(values, "KB:", kb, "Query:", query)

        if kb and not query:
            entailed = False

    if entailed:
        print("\nQuery is ENTAILED by Knowledge Base")
    else:
        print("\nQuery is NOT ENTAILED by Knowledge Base")


entailment()
