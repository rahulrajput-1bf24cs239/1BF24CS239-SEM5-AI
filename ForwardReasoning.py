import itertools

def parse_predicate(pred_str):
    name, args = pred_str.split('(')
    args = [arg.strip() for arg in args[:-1].split(',')]
    return name.strip(), args

def format_predicate(name, args):
    return f"{name}({', '.join(args)})"

def is_variable(term):
    return term[0].islower()

def substitute(predicate, theta):
    name, args = parse_predicate(predicate)
    new_args = [theta.get(arg, arg) for arg in args]
    return format_predicate(name, new_args)

def unify(pred1, pred2):
    name1, args1 = parse_predicate(pred1)
    name2, args2 = parse_predicate(pred2)
    
    if name1 != name2 or len(args1) != len(args2):
        return None
    
    theta = {}
    for a1, a2 in zip(args1, args2):
        a1 = theta.get(a1, a1)
        a2 = theta.get(a2, a2)
        
        if a1 == a2:
            continue
        elif is_variable(a1):
            theta[a1] = a2
        elif is_variable(a2):
            theta[a2] = a1
        else:
            return None
    return theta

def forward_chaining(facts, rules, query):
    known_facts = set(facts)
    
    if query in known_facts:
        return True, known_facts

    step = 1
    while True:
        new_facts = set()
        
        for premises, conclusion in rules:
            for fact_combo in itertools.permutations(known_facts, len(premises)):
                theta = {}
                possible = True
                
                for premise, fact in zip(premises, fact_combo):
                    sub_premise = substitute(premise, theta)
                    unification = unify(sub_premise, fact)
                    
                    if unification is None:
                        possible = False
                        break
                    theta.update(unification)
                
                if possible:
                    inferred_fact = substitute(conclusion, theta)
                    if inferred_fact not in known_facts and inferred_fact not in new_facts:
                        print(f"Step {step}: Inferred {inferred_fact} using {theta}")
                        step += 1
                        new_facts.add(inferred_fact)
                        
                        if inferred_fact == query:
                            known_facts.update(new_facts)
                            return True, known_facts
                            
        if not new_facts:
            break
            
        known_facts.update(new_facts)
        
    return False, known_facts

facts = [
    "American(West)",
    "Missile(M1)",
    "Owns(Nono, M1)",
    "Enemy(Nono, America)"
]

rules = [
    (["Missile(x)"], "Weapon(x)"),
    (["Missile(x)", "Owns(Nono, x)"], "Sells(West, x, Nono)"),
    (["Enemy(x, America)"], "Hostile(x)"),
    (["American(x)", "Weapon(y)", "Sells(x, y, z)", "Hostile(z)"], "Criminal(x)")
]

query = "Criminal(West)"

print(f"Attempting to prove: {query}\n" + "-"*40)
is_proven, final_kb = forward_chaining(facts, rules, query)

print("-"*40)
if is_proven:
    print(f"SUCCESS: '{query}' is PROVEN!")
else:
    print(f"FAILURE: '{query}' cannot be proven from the knowledge base.")
