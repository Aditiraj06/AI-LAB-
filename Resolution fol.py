
def unify(x, y, subs):
    if x == y:
        return subs

    if isinstance(x, str) and x.islower():
        subs[x] = y
        return subs

    if isinstance(y, str) and y.islower():
        subs[y] = x
        return subs

    return None


def apply_substitution(literal, subs):
    for var, value in subs.items():
        literal = literal.replace(var, value)
    return literal



def resolve(clause1, clause2):
    resolvents = []

    for lit1 in clause1:
        for lit2 in clause2:

            # Check for complementary literals
            if lit1.startswith("~") and lit1[1:] == lit2:
                resolvents.append(
                    [x for x in clause1 if x != lit1] +
                    [x for x in clause2 if x != lit2]
                )

            elif lit2.startswith("~") and lit2[1:] == lit1:
                resolvents.append(
                    [x for x in clause1 if x != lit1] +
                    [x for x in clause2 if x != lit2]
                )

    return resolvents


# Main program
def resolution(KB, query):

    KB.append(["~" + query])

    print("Initial Clauses:")
    for clause in KB:
        print(clause)

    while True:
        new_clauses = []

        for i in range(len(KB)):
            for j in range(i + 1, len(KB)):

                resolvents = resolve(KB[i], KB[j])

                for clause in resolvents:
                    if len(clause) == 0:
                        print("\nEmpty clause obtained!")
                        print("Contradiction found.")
                        print("Query is TRUE.")
                        return True

                    if clause not in KB and clause not in new_clauses:
                        new_clauses.append(clause)

        if not new_clauses:
            print("\nNo more resolvents.")
            print("Query cannot be proved.")
            return False

        KB.extend(new_clauses)

        print("\nNew Clauses:")
        for clause in new_clauses:
            print(clause)




KB = [
    ["~P", "Q"],
    ["P"]
]

query = "Q"

resolution(KB, query)