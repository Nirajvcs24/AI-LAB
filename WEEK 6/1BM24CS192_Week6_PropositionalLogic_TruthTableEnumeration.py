import itertools


def evaluate(expr, model):
    """Evaluates propositional logic expressions under a model."""
    if isinstance(expr, str):
        return model[expr]

    op = expr[0]
    if op == "NOT":
        return not evaluate(expr[1], model)
    elif op == "AND":
        return evaluate(expr[1], model) and evaluate(expr[2], model)
    elif op == "OR":
        return evaluate(expr[1], model) or evaluate(expr[2], model)
    elif op == "IMPLIES":
        return (not evaluate(expr[1], model)) or evaluate(expr[2], model)
    raise ValueError(f"Unknown operator: {op}")


def format_expr(expr):
    """Converts tuple AST expressions into readable propositional logic strings."""
    if isinstance(expr, str):
        return expr

    op = expr[0]
    if op == "NOT":
        inner = format_expr(expr[1])
        if isinstance(expr[1], tuple) and expr[1][0] in ("AND", "OR", "IMPLIES"):
            return f"~({inner})"
        return f"~{inner}"

    left = format_expr(expr[1])
    right = format_expr(expr[2])
    symbols_map = {"AND": "∧", "OR": "∨", "IMPLIES": "→"}
    return f"({left} {symbols_map[op]} {right})"


def print_initial_args(symbols, sentences, queries):
    """Prints the initial symbols, knowledge base sentences, and queries."""
    print("=== Initial Arguments ===")
    print(f"Symbols ({len(symbols)}): {', '.join(symbols)}")

    print("\nKnowledge Base (KB) Sentences:")
    for idx, sent in enumerate(sentences, start=1):
        print(f"  S{idx}: {format_expr(sent)}    {sent}")

    print("\nQueries:")
    for q_name, q_expr in queries.items():
        print(f"  {q_name}: {format_expr(q_expr)}    {q_expr}")
    print()


def check_all_queries(symbols, sentences, queries):
    """Generates the truth table showing KB and multiple queries at once."""
    print_initial_args(symbols, sentences, queries)

    query_names = list(queries.keys())
    s_headers = [f"S{i + 1}" for i in range(len(sentences))]

    # Table Header
    header = (
        f"{' | '.join(symbols)} | {' | '.join(s_headers)} | **KB** | "
        + " | ".join(query_names)
    )
    print("=" * len(header))
    print(header)
    print("=" * len(header))

    # Track entailment status for each query
    entails = {q: True for q in queries}

    # Iterate through all 2^n truth assignments
    for values in itertools.product([True, False], repeat=len(symbols)):
        model = dict(zip(symbols, values))

        # Evaluate KB sentences
        s_vals = [evaluate(sent, model) for sent in sentences]
        kb_val = all(s_vals)

        # Evaluate each query for the current row
        q_vals = {}
        for q_name, q_expr in queries.items():
            val = evaluate(q_expr, model)
            q_vals[q_name] = val

            # Entailment check: If KB is True, Query MUST be True
            if kb_val and not val:
                entails[q_name] = False

        # Formatting row outputs
        sym_str = " | ".join(" T " if model[s] else " F " for s in symbols)
        s_str = " | ".join(f"{'T' if v else 'F'}  " for v in s_vals).rstrip()
        kb_str = " T  " if kb_val else " F  "
        q_str = " | ".join(f"  {'T' if q_vals[q] else 'F'}   " for q in query_names)

        print(f"{sym_str} | {s_str} |  {kb_str} | {q_str}")

    print("=" * len(header))

    # Print Final Summary of Entailments
    print("\n=== Final Entailment Results ===")
    for q_name, result in entails.items():
        symbol = "⊨" if result else "⊭"
        status = "ENTAILED" if result else "NOT ENTAILED"
        print(f"• KB {symbol} ({q_name}) : {status}")


# --- Setup Problem ---
symbols = ["P", "Q", "R"]

# KB: (Q -> P) AND (P -> ~Q) AND (Q v R)
kb_sentences = [
    ("IMPLIES", "Q", "P"),
    ("IMPLIES", "P", ("NOT", "Q")),
    ("OR", "Q", "R"),
]

# Two queries to test: one that passes (R) and one that fails (R -> P)
queries = {
    "α1: R": "R",
    "α2: R -> P": ("IMPLIES", "R", "P"),
}

# --- Execute ---
check_all_queries(symbols, kb_sentences, queries)
