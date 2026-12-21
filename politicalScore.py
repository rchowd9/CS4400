# Example automation script for net worth vs. political outlook analysis

def political_score(political_outlook):
    """
    Returns a score based on political outlook.
    This is a placeholder function — replace with the actual logic from Exercise 16.11.
    """
    scores = {
        "liberal": 10,
        "moderate": 5,
        "conservative": 0
    }
    return scores.get(political_outlook.lower(), 0)

def net_worth_score(net_worth):
    """
    Returns a score based on net worth.
    Replace with the actual logic from Exercise 16.11.
    """
    if net_worth < 100000:
        return 0
    elif net_worth < 500000:
        return 10
    else:
        return 20

def analyze_person(name, net_worth, political_outlook):
    """
    Analyzes a single person and returns a combined score.
    """
    pol_score = political_score(political_outlook)
    nw_score = net_worth_score(net_worth)
    combined = pol_score + nw_score
    return {
        "name": name,
        "net_worth": net_worth,
        "political_outlook": political_outlook,
        "political_score": pol_score,
        "net_worth_score": nw_score,
        "combined_score": combined
    }

# Example data: several people with different net worth and political outlook
people = [
    ("Alice", 200000, "moderate"),
    ("Bob", 1000000, "liberal"),
    ("Carol", 50000, "conservative"),
    ("David", 10000000, "moderate"),
    ("Eve", 20000, "liberal")
]

# Run analysis for each person
results = [analyze_person(*p) for p in people]

# Display results
for r in results:
    print(f"{r['name']}: Net worth ${r['net_worth']:,}, "
          f"Political score {r['political_score']}, "
          f"Net worth score {r['net_worth_score']}, "
          f"Combined score {r['combined_score']}")
