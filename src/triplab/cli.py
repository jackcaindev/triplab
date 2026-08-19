import sys
from triplab.agent import run_research


def main() -> int:
    question = sys.argv[1] if len(sys.argv) > 1 else "Castles near Koblenz actually worth the travel time"
    recs, result = run_research(question)

    print("\n--- tokens ---")
    print(result.token_usage)

    if recs is None:
        print("\nVALIDATION FAILED — raw:")
        print(result.raw)
        return 1

    for c in recs.cards:
        print(f"\n{c.title}\n  {c.travel_time}\n  {c.ranks}\n  {len(c.sources)} sources")
    return 0