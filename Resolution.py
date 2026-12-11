def is_variable(term):
    return isinstance(term, str) and term.startswith("?")

def parse_literal(lit_str):
    lit_str = lit_str.strip()
    is_negated = lit_str.startswith("~")
    if is_negated:
        lit_str = lit_str[1:]
    pred, args_str = lit_str.split("(")
    args = [arg.strip() for arg in args_str[:-1].split(",")]
    return (is_negated, pred.strip(), args)

def format_literal(lit):
    neg = "~" if lit[0] else ""
    return f"{neg}{lit[1]}({', '.join(lit[2])})"

def format_clause(clause):
    if not clause:
        return "EMPTY CLAUSE"
    return " v ".join(format_literal(lit) for lit in clause)

def unify(x, y, subst=None):
    if subst is None:
        subst = {}
    if subst is False:
        return False
    if x == y:
        return subst
    if is_variable(x):
        return unify_var(x, y, subst)
    if is_variable(y):
        return unify_var(y, x, subst)
    if isinstance(x, list) and isinstance(y, list) and len(x) == len(y):
        for a, b in zip(x, y):
            subst = unify(a, b, subst)
        return subst
    return False

def unify_var(var, x, subst):
    if var in subst:
        return unify(subst[var], x, subst)
    if x in subst:
        return unify(var, subst[x], subst)
    new_subst = subst.copy()
    new_subst[var] = x
    return new_subst

def apply_subst(clause, subst):
    new_clause = []
    for is_neg, pred, args in clause:
        new_args = []
        for arg in args:
            while is_variable(arg) and arg in subst:
                arg = subst[arg]
            new_args.append(arg)
        new_clause.append((is_neg, pred, new_args))
    return new_clause

var_counter = 0

def standardize_apart(clause):
    global var_counter
    var_counter += 1
    mapping = {}
    new_clause = []
    for is_neg, pred, args in clause:
        new_args = []
        for arg in args:
            if is_variable(arg):
                if arg not in mapping:
                    mapping[arg] = f"{arg}_{var_counter}"
                new_args.append(mapping[arg])
            else:
                new_args.append(arg)
        new_clause.append((is_neg, pred, new_args))
    return new_clause

def resolve(ci, cj):
    resolvents = []
    ci = standardize_apart(ci)
    cj = standardize_apart(cj)

    for i, lit1 in enumerate(ci):
        for j, lit2 in enumerate(cj):
            if lit1[1] == lit2[1] and lit1[0] != lit2[0]:
                subst = unify(lit1[2], lit2[2])
                if subst is not False:
                    new_ci = [l for idx, l in enumerate(ci) if idx != i]
                    new_cj = [l for idx, l in enumerate(cj) if idx != j]
                    resolvent = apply_subst(new_ci + new_cj, subst)
                    unique_resolvent = []
                    for l in resolvent:
                        if l not in unique_resolvent:
                            unique_resolvent.append(l)
                    resolvents.append(unique_resolvent)
    return resolvents

def fol_resolution(kb_strings, query_string):
    clauses = [[parse_literal(lit) for lit in clause] for clause in kb_strings]
    q_neg, q_pred, q_args = parse_literal(query_string)
    negated_query = [(not q_neg, q_pred, q_args)]
    clauses.append(negated_query)

    print(f"Negated Query added: {format_clause(negated_query)}\n")

    new_clauses = []
    step = 1

    while True:
        n = len(clauses)
        pairs = [(clauses[i], clauses[j]) for i in range(n) for j in range(i + 1, n)]

        for (ci, cj) in pairs:
            resolvents = resolve(ci, cj)
            for res in resolvents:
                if len(res) == 0:
                    print(f"Step {step}: Resolved [{format_clause(ci)}] AND [{format_clause(cj)}]")
                    print(f"   => {format_clause(res)}")
                    return True
                if res not in clauses and res not in new_clauses:
                    print(f"Step {step}: Resolved [{format_clause(ci)}] AND [{format_clause(cj)}]")
                    print(f"   => {format_clause(res)}")
                    new_clauses.append(res)
                    step += 1

        if not new_clauses:
            return False

        clauses.extend(new_clauses)
        new_clauses = []

if __name__ == "__main__":
    knowledge_base = [
        ["Man(Marcus)"],
        ["Pompeian(Marcus)"],
        ["~Pompeian(?x)", "Roman(?x)"],
        ["Ruler(Caesar)"],
        ["~Roman(?x)", "LoyalTo(?x, Caesar)", "Hate(?x, Caesar)"],
        ["~Person(?x)", "~Ruler(?y)", "~TryAssassinate(?x, ?y)", "~LoyalTo(?x, ?y)"],
        ["TryAssassinate(Marcus, Caesar)"],
        ["~Man(?x)", "Person(?x)"]
    ]

    query = "Hate(Marcus, Caesar)"

    print(f"Query to prove: {query}")
    is_proven = fol_resolution(knowledge_base, query)

    if is_proven:
        print(f"\nSUCCESS: '{query}' is PROVEN from the Knowledge Base.")
    else:
        print(f"\nFAILURE: '{query}' CANNOT be proven from the Knowledge Base.")
